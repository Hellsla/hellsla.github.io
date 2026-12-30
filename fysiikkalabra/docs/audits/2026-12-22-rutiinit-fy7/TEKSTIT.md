# FY7:n rutiiniharjoitukset: tekstit, esimerkkivastaukset ja kuvat (työjono 103.7, vaihe 2)

Tiedosto on koottu pohjista (`python3 docs/audits/2026-12-22-rutiinit-fy7/tekstit.py`). Luvut `{{x}}` arvotaan. Kaikki 12 pohjaa ovat paikoillaan (`rutiinit/FY7/`); esimerkit ja kuvat: [OPETTAJALLE.md](OPETTAJALLE.md).

## 1. Suoran johtimen magneettikenttä (fy7-3, `fy7-r-suora-johdin`)

### kentta

![kentta](../../../assets/pics/fy7/fy7-3-wire-field.webp)

**Esimerkki:** Pitkässä suorassa johtimessa kulkee virta $2{,}77\,\text{A}$. Mikä on johtimen aiheuttama magneettivuon tiheys $1{,}72\,\text{cm}$:n etäisyydellä johtimesta? Vastaa yksikössä $\mu\text{T}$.

**Vastaus:** 32,2 (yksikkö: µT)

**Suomi** (Suoran johtimen magneettikenttä)

- Tilanne (kaapeli): Pitkässä suorassa johtimessa kulkee virta ${{i}}\,\text{A}$.
- Kysymys: Mikä on johtimen aiheuttama magneettivuon tiheys ${{r}}\,\text{cm}$:n etäisyydellä johtimesta? Vastaa yksikössä $\mu\text{T}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $I={{i}}\,\text{A}$, $r={{r}}\,\text{cm}$, $\mu_0=4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}$. Kysytty: magneettivuon tiheys $B$.
- Ratkaisu 2: **Periaate.** Suoran virtajohtimen ympärille syntyy magneettikenttä, jonka voimakkuus pienenee etäisyyden kasvaessa.
- Ratkaisu 3: **Kaava.** $B=\dfrac{\mu_0 I}{2\pi r}$
- Ratkaisu 4: **Muunnokset.** Pituus on senttimetreinä: $1\,\text{cm}=0{,}01\,\text{m}$.
- Ratkaisu 5: **Sijoitus.** $B=\dfrac{4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}\cdot{{i}}\,\text{A}}{2\pi\cdot{{r}}\cdot0{,}01\,\text{m}}$
- Ratkaisu 6: **Vastaus.** $B={{a}}\,\mu\text{T}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Maan magneettikenttä on noin $50\,\mu\text{T}$. Mitä suurempi virta ja mitä lähempänä johdinta, sitä vahvempi on kenttä.
- Virhepalaute kentta-2pi (`mu * i / r * 100000000`): Suoran johtimen kentän kaavassa nimittäjässä on myös $2\pi$.
- Virhepalaute kentta-cm (`mu * i / (2 * 3.1416 * r) * 1000000`): Muunna etäisyys metreiksi ennen sijoitusta.
- Kuvan vaihtoteksti: Suoran virtajohtimen magneettikenttä: kenttäviivat ovat johdinta kiertäviä ympyröitä. Oikealla sama kuva johtimen päästä katsottuna ja kompasseja.

**English** (Magnetic field of a straight wire)

- Tilanne (kaapeli): A long straight wire carries a current of ${{i}}\,\text{A}$.
- Kysymys: What is the magnetic flux density caused by the wire ${{r}}\,\text{cm}$ away from it? Answer in $\mu\text{T}$.
- Ratkaisu 1: **Given and asked.** Given: $I={{i}}\,\text{A}$, $r={{r}}\,\text{cm}$, $\mu_0=4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}$. Asked: the magnetic flux density $B$.
- Ratkaisu 2: **Principle.** A magnetic field forms around a straight current-carrying wire and weakens as the distance grows.
- Ratkaisu 3: **Formula.** $B=\dfrac{\mu_0 I}{2\pi r}$
- Ratkaisu 4: **Conversions.** The length is in centimetres: $1\,\text{cm}=0.01\,\text{m}$.
- Ratkaisu 5: **Substitution.** $B=\dfrac{4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}\cdot{{i}}\,\text{A}}{2\pi\cdot{{r}}\cdot0.01\,\text{m}}$
- Ratkaisu 6: **Answer.** $B={{a}}\,\mu\text{T}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The Earth's magnetic field is about $50\,\mu\text{T}$. The larger the current and the closer to the wire, the stronger the field.
- Virhepalaute kentta-2pi (`mu * i / r * 100000000`): The formula for a straight wire has $2\pi$ in the denominator too.
- Virhepalaute kentta-cm (`mu * i / (2 * 3.1416 * r) * 1000000`): Convert the distance to metres before substituting.
- Kuvan vaihtoteksti: The magnetic field of a straight current-carrying wire: the field lines are circles around the wire. On the right the same seen from the end of the wire, with compasses.

**Selkosuomi** (Suoran johtimen magneettikenttä)

- Tilanne (kaapeli): Pitkässä suorassa johtimessa kulkee virta ${{i}}\,\text{A}$.
- Kysymys: Mikä on johtimen aiheuttama magneettivuon tiheys ${{r}}\,\text{cm}$:n etäisyydellä johtimesta? Vastaa yksikössä $\mu\text{T}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $I={{i}}\,\text{A}$, $r={{r}}\,\text{cm}$, $\mu_0=4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}$. Kysytty: magneettivuon tiheys $B$.
- Ratkaisu 2: **Periaate.** Sähkövirta tekee johtimen ympärille magneettikentän. Kenttä heikkenee, kun etäisyys kasvaa.
- Ratkaisu 3: **Kaava.** $B=\dfrac{\mu_0 I}{2\pi r}$
- Ratkaisu 4: **Muunnokset.** Pituus on senttimetreinä: $1\,\text{cm}=0{,}01\,\text{m}$.
- Ratkaisu 5: **Laskeminen.** $B=\dfrac{4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}\cdot{{i}}\,\text{A}}{2\pi\cdot{{r}}\cdot0{,}01\,\text{m}}$
- Ratkaisu 6: **Vastaus.** $B={{a}}\,\mu\text{T}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Maan magneettikenttä on noin $50\,\mu\text{T}$. Mitä suurempi virta ja mitä lähempänä johdinta, sitä vahvempi on kenttä.
- Virhepalaute kentta-2pi (`mu * i / r * 100000000`): Kaavassa on nimittäjässä myös $2\pi$.
- Virhepalaute kentta-cm (`mu * i / (2 * 3.1416 * r) * 1000000`): Muunna etäisyys metreiksi ennen sijoitusta.
- Kuvan vaihtoteksti: Suoran johtimen magneettikenttä. Kenttäviivat ovat ympyröitä johtimen ympärillä. Oikealla sama kuva johtimen päästä katsottuna.

### virta

![virta](../../../assets/pics/fy7/fy7-3-wire-field.webp)

**Esimerkki:** Pitkässä suorassa johtimessa kulkee tasavirta. Johtimen aiheuttama magneettivuon tiheys $6{,}61\,\text{cm}$:n etäisyydellä johtimesta on $36{,}3\,\mu\text{T}$. Kuinka suuri virta johtimessa kulkee?

**Vastaus:** 12,0 (yksikkö: A)

**Suomi** (Suoran johtimen magneettikenttä)

- Tilanne (kaapeli): Pitkässä suorassa johtimessa kulkee tasavirta. Johtimen aiheuttama magneettivuon tiheys ${{r}}\,\text{cm}$:n etäisyydellä johtimesta on ${{B}}\,\mu\text{T}$.
- Kysymys: Kuinka suuri virta johtimessa kulkee?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $B={{B}}\,\mu\text{T}$, $r={{r}}\,\text{cm}$, $\mu_0=4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}$. Kysytty: virta $I$.
- Ratkaisu 2: **Periaate.** Suoran virtajohtimen ympärille syntyy magneettikenttä, jonka voimakkuus pienenee etäisyyden kasvaessa.
- Ratkaisu 3: **Kaava.** $B=\dfrac{\mu_0 I}{2\pi r}\;\Rightarrow\; I=\dfrac{2\pi r B}{\mu_0}$
- Ratkaisu 4: **Muunnokset.** $1\,\text{cm}=0{,}01\,\text{m}$ ja $1\,\mu\text{T}=10^{-6}\,\text{T}$.
- Ratkaisu 5: **Sijoitus.** $I=\dfrac{2\pi\cdot{{r}}\cdot0{,}01\,\text{m}}{4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}}\cdot{{B}}\cdot10^{-6}\,\text{T}$
- Ratkaisu 6: **Vastaus.** $I={{a}}\,\text{A}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Muutaman tai muutaman kymmenen ampeerin virta on tavallinen kodin ja teollisuuden johtimissa.
- Virhepalaute virta-2pi (`r * B / mu / 100000000`): Ratkaistussa kaavassa osoittajassa on $2\pi$.
- Kuvan vaihtoteksti: Suoran virtajohtimen magneettikenttä: kenttäviivat ovat johdinta kiertäviä ympyröitä. Oikealla sama kuva johtimen päästä katsottuna ja kompasseja.

**English** (Magnetic field of a straight wire)

- Tilanne (kaapeli): A long straight wire carries a direct current. The magnetic flux density caused by the wire ${{r}}\,\text{cm}$ away from it is ${{B}}\,\mu\text{T}$.
- Kysymys: How large is the current in the wire?
- Ratkaisu 1: **Given and asked.** Given: $B={{B}}\,\mu\text{T}$, $r={{r}}\,\text{cm}$, $\mu_0=4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}$. Asked: the current $I$.
- Ratkaisu 2: **Principle.** A magnetic field forms around a straight current-carrying wire and weakens as the distance grows.
- Ratkaisu 3: **Formula.** $B=\dfrac{\mu_0 I}{2\pi r}\;\Rightarrow\; I=\dfrac{2\pi r B}{\mu_0}$
- Ratkaisu 4: **Conversions.** $1\,\text{cm}=0.01\,\text{m}$ and $1\,\mu\text{T}=10^{-6}\,\text{T}$.
- Ratkaisu 5: **Substitution.** $I=\dfrac{2\pi\cdot{{r}}\cdot0.01\,\text{m}}{4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}}\cdot{{B}}\cdot10^{-6}\,\text{T}$
- Ratkaisu 6: **Answer.** $I={{a}}\,\text{A}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** A current of a few amperes or tens of amperes is ordinary in household and industrial wires.
- Virhepalaute virta-2pi (`r * B / mu / 100000000`): The solved formula has $2\pi$ in the numerator.
- Kuvan vaihtoteksti: The magnetic field of a straight current-carrying wire: the field lines are circles around the wire. On the right the same seen from the end of the wire, with compasses.

**Selkosuomi** (Suoran johtimen magneettikenttä)

- Tilanne (kaapeli): Pitkässä suorassa johtimessa kulkee tasavirta. Johtimen aiheuttama magneettivuon tiheys ${{r}}\,\text{cm}$:n etäisyydellä johtimesta on ${{B}}\,\mu\text{T}$.
- Kysymys: Kuinka suuri virta johtimessa kulkee?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $B={{B}}\,\mu\text{T}$, $r={{r}}\,\text{cm}$, $\mu_0=4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}$. Kysytty: virta $I$.
- Ratkaisu 2: **Periaate.** Sähkövirta tekee johtimen ympärille magneettikentän. Kenttä heikkenee, kun etäisyys kasvaa.
- Ratkaisu 3: **Kaava.** $B=\dfrac{\mu_0 I}{2\pi r}\;\Rightarrow\; I=\dfrac{2\pi r B}{\mu_0}$
- Ratkaisu 4: **Muunnokset.** $1\,\text{cm}=0{,}01\,\text{m}$ ja $1\,\mu\text{T}=10^{-6}\,\text{T}$.
- Ratkaisu 5: **Laskeminen.** $I=\dfrac{2\pi\cdot{{r}}\cdot0{,}01\,\text{m}}{4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}}\cdot{{B}}\cdot10^{-6}\,\text{T}$
- Ratkaisu 6: **Vastaus.** $I={{a}}\,\text{A}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Muutaman tai muutaman kymmenen ampeerin virta on tavallinen johtimissa.
- Virhepalaute virta-2pi (`r * B / mu / 100000000`): Ratkaistussa kaavassa osoittajassa on $2\pi$.
- Kuvan vaihtoteksti: Suoran johtimen magneettikenttä. Kenttäviivat ovat ympyröitä johtimen ympärillä. Oikealla sama kuva johtimen päästä katsottuna.

### etaisyys

![etaisyys](../../../assets/pics/fy7/fy7-3-wire-field.webp)

**Esimerkki:** Pitkässä suorassa johtimessa kulkee virta $9{,}48\,\text{A}$. Kuinka kaukana johtimesta johtimen aiheuttama magneettivuon tiheys on $44{,}1\,\mu\text{T}$? Vastaa yksikössä $\text{cm}$.

**Vastaus:** 4,30 (yksikkö: cm)

**Suomi** (Suoran johtimen magneettikenttä)

- Tilanne (kaapeli): Pitkässä suorassa johtimessa kulkee virta ${{i}}\,\text{A}$.
- Kysymys: Kuinka kaukana johtimesta johtimen aiheuttama magneettivuon tiheys on ${{B}}\,\mu\text{T}$? Vastaa yksikössä $\text{cm}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $I={{i}}\,\text{A}$, $B={{B}}\,\mu\text{T}$, $\mu_0=4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}$. Kysytty: etäisyys $r$.
- Ratkaisu 2: **Periaate.** Suoran virtajohtimen ympärille syntyy magneettikenttä, jonka voimakkuus pienenee etäisyyden kasvaessa.
- Ratkaisu 3: **Kaava.** $B=\dfrac{\mu_0 I}{2\pi r}\;\Rightarrow\; r=\dfrac{\mu_0 I}{2\pi B}$
- Ratkaisu 4: **Muunnokset.** $1\,\mu\text{T}=10^{-6}\,\text{T}$. Tulos muunnetaan senttimetreiksi.
- Ratkaisu 5: **Sijoitus.** $r=\dfrac{4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}\cdot{{i}}\,\text{A}}{2\pi\cdot{{B}}\cdot10^{-6}\,\text{T}}$
- Ratkaisu 6: **Vastaus.** $r={{a}}\,\text{cm}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Mitä heikompi kenttä, sitä kauempana johtimesta ollaan.
- Virhepalaute etaisyys-2pi (`mu * i / B * 100000000`): Nimittäjässä on myös $2\pi$.
- Kuvan vaihtoteksti: Suoran virtajohtimen magneettikenttä: kenttäviivat ovat johdinta kiertäviä ympyröitä. Oikealla sama kuva johtimen päästä katsottuna ja kompasseja.

**English** (Magnetic field of a straight wire)

- Tilanne (kaapeli): A long straight wire carries a current of ${{i}}\,\text{A}$.
- Kysymys: At what distance is the flux density caused by the wire ${{B}}\,\mu\text{T}$? Answer in $\text{cm}$.
- Ratkaisu 1: **Given and asked.** Given: $I={{i}}\,\text{A}$, $B={{B}}\,\mu\text{T}$, $\mu_0=4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}$. Asked: the distance $r$.
- Ratkaisu 2: **Principle.** A magnetic field forms around a straight current-carrying wire and weakens as the distance grows.
- Ratkaisu 3: **Formula.** $B=\dfrac{\mu_0 I}{2\pi r}\;\Rightarrow\; r=\dfrac{\mu_0 I}{2\pi B}$
- Ratkaisu 4: **Conversions.** $1\,\mu\text{T}=10^{-6}\,\text{T}$. The result is converted to centimetres.
- Ratkaisu 5: **Substitution.** $r=\dfrac{4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}\cdot{{i}}\,\text{A}}{2\pi\cdot{{B}}\cdot10^{-6}\,\text{T}}$
- Ratkaisu 6: **Answer.** $r={{a}}\,\text{cm}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The weaker the field, the farther from the wire one is.
- Virhepalaute etaisyys-2pi (`mu * i / B * 100000000`): There is $2\pi$ in the denominator too.
- Kuvan vaihtoteksti: The magnetic field of a straight current-carrying wire: the field lines are circles around the wire. On the right the same seen from the end of the wire, with compasses.

**Selkosuomi** (Suoran johtimen magneettikenttä)

- Tilanne (kaapeli): Pitkässä suorassa johtimessa kulkee virta ${{i}}\,\text{A}$.
- Kysymys: Kuinka kaukana johtimesta johtimen aiheuttama magneettivuon tiheys on ${{B}}\,\mu\text{T}$? Vastaa yksikössä $\text{cm}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $I={{i}}\,\text{A}$, $B={{B}}\,\mu\text{T}$, $\mu_0=4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}$. Kysytty: etäisyys $r$.
- Ratkaisu 2: **Periaate.** Sähkövirta tekee johtimen ympärille magneettikentän. Kenttä heikkenee, kun etäisyys kasvaa.
- Ratkaisu 3: **Kaava.** $B=\dfrac{\mu_0 I}{2\pi r}\;\Rightarrow\; r=\dfrac{\mu_0 I}{2\pi B}$
- Ratkaisu 4: **Muunnokset.** $1\,\mu\text{T}=10^{-6}\,\text{T}$. Tulos muunnetaan senttimetreiksi.
- Ratkaisu 5: **Laskeminen.** $r=\dfrac{4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}\cdot{{i}}\,\text{A}}{2\pi\cdot{{B}}\cdot10^{-6}\,\text{T}}$
- Ratkaisu 6: **Vastaus.** $r={{a}}\,\text{cm}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Mitä heikompi kenttä, sitä kauempana johtimesta.
- Virhepalaute etaisyys-2pi (`mu * i / B * 100000000`): Nimittäjässä on myös $2\pi$.
- Kuvan vaihtoteksti: Suoran johtimen magneettikenttä. Kenttäviivat ovat ympyröitä johtimen ympärillä. Oikealla sama kuva johtimen päästä katsottuna.

## 2. Käämin magneettikenttä (fy7-3, `fy7-r-kaami`)

### kentta

![kentta](../../../assets/pics/fy7/fy7-3-coil-dims.webp)

**Esimerkki:** Pitkässä käämissä on $288$ kierrosta, sen pituus on $44{,}1\,\text{cm}$ ja siinä kulkee virta $1{,}78\,\text{A}$. Mikä on magneettivuon tiheys käämin sisällä? Vastaa yksikössä $\text{mT}$.

**Vastaus:** 1,46 (yksikkö: mT)

**Suomi** (Käämin magneettikenttä)

- Tilanne (labra): Pitkässä käämissä on ${{N}}$ kierrosta, sen pituus on ${{l}}\,\text{cm}$ ja siinä kulkee virta ${{i}}\,\text{A}$.
- Kysymys: Mikä on magneettivuon tiheys käämin sisällä? Vastaa yksikössä $\text{mT}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $N={{N}}$, $l={{l}}\,\text{cm}$, $I={{i}}\,\text{A}$, $\mu_0=4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}$. Kysytty: magneettivuon tiheys $B$.
- Ratkaisu 2: **Periaate.** Pitkän käämin sisällä magneettikenttä on lähes tasainen, ja sen voimakkuus riippuu virrasta ja kierroksista pituusyksikköä kohti.
- Ratkaisu 3: **Kaava.** $B=\mu_0\dfrac{N}{l}I$
- Ratkaisu 4: **Muunnokset.** Pituus on senttimetreinä: $1\,\text{cm}=0{,}01\,\text{m}$.
- Ratkaisu 5: **Sijoitus.** $B=4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}\cdot\dfrac{ {{N}} }{ {{l}}\cdot0{,}01\,\text{m}}\cdot{{i}}\,\text{A}$
- Ratkaisu 6: **Vastaus.** $B={{a}}\,\text{mT}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Käämin kenttä on millitesloja tai milliteslan osia: paljon vahvempi kuin suoran johtimen kenttä senttimetrin päässä samalla virralla.
- Virhepalaute kentta-cm (`mu * N * i / l * 1000`): Muunna käämin pituus metreiksi ennen sijoitusta.
- Kuvan vaihtoteksti: Pitkä käämi: johdinta on kierretty sylinterin ympärille. Yläpuolella oleva jana merkitsee käämin pituutta, alanuoli virtaa ja käämin sisällä oleva nuoli magneettikenttää.

**English** (Magnetic field of a coil)

- Tilanne (labra): A long coil has ${{N}}$ turns, its length is ${{l}}\,\text{cm}$ and it carries a current of ${{i}}\,\text{A}$.
- Kysymys: What is the magnetic flux density inside the coil? Answer in $\text{mT}$.
- Ratkaisu 1: **Given and asked.** Given: $N={{N}}$, $l={{l}}\,\text{cm}$, $I={{i}}\,\text{A}$, $\mu_0=4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}$. Asked: the magnetic flux density $B$.
- Ratkaisu 2: **Principle.** Inside a long coil the magnetic field is nearly uniform, and its strength depends on the current and the number of turns per unit length.
- Ratkaisu 3: **Formula.** $B=\mu_0\dfrac{N}{l}I$
- Ratkaisu 4: **Conversions.** The length is in centimetres: $1\,\text{cm}=0.01\,\text{m}$.
- Ratkaisu 5: **Substitution.** $B=4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}\cdot\dfrac{ {{N}} }{ {{l}}\cdot0.01\,\text{m}}\cdot{{i}}\,\text{A}$
- Ratkaisu 6: **Answer.** $B={{a}}\,\text{mT}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The field of a coil is milliteslas or fractions of a millitesla: much stronger than the field one centimetre from a straight wire with the same current.
- Virhepalaute kentta-cm (`mu * N * i / l * 1000`): Convert the length of the coil to metres before substituting.
- Kuvan vaihtoteksti: A long coil: a wire wound around a cylinder. The segment above marks the length of the coil, the lower arrow the current and the arrow inside the coil the magnetic field.

**Selkosuomi** (Käämin magneettikenttä)

- Tilanne (labra): Pitkässä käämissä on ${{N}}$ kierrosta, sen pituus on ${{l}}\,\text{cm}$ ja siinä kulkee virta ${{i}}\,\text{A}$.
- Kysymys: Mikä on magneettivuon tiheys käämin sisällä? Vastaa yksikössä $\text{mT}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $N={{N}}$, $l={{l}}\,\text{cm}$, $I={{i}}\,\text{A}$, $\mu_0=4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}$. Kysytty: magneettivuon tiheys $B$.
- Ratkaisu 2: **Periaate.** Pitkän käämin sisällä kenttä on lähes sama joka kohdassa. Se riippuu virrasta ja kierrosten määrästä metriä kohti.
- Ratkaisu 3: **Kaava.** $B=\mu_0\dfrac{N}{l}I$
- Ratkaisu 4: **Muunnokset.** Pituus on senttimetreinä: $1\,\text{cm}=0{,}01\,\text{m}$.
- Ratkaisu 5: **Laskeminen.** $B=4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}\cdot\dfrac{ {{N}} }{ {{l}}\cdot0{,}01\,\text{m}}\cdot{{i}}\,\text{A}$
- Ratkaisu 6: **Vastaus.** $B={{a}}\,\text{mT}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Käämin kenttä on paljon vahvempi kuin suoran johtimen kenttä senttimetrin päässä, kun virta on sama.
- Virhepalaute kentta-cm (`mu * N * i / l * 1000`): Muunna käämin pituus metreiksi ennen sijoitusta.
- Kuvan vaihtoteksti: Pitkä käämi. Yläpuolella oleva viiva näyttää käämin pituuden. Alanuoli näyttää virran ja sisällä oleva nuoli magneettikentän.

### virta

![virta](../../../assets/pics/fy7/fy7-3-coil-dims.webp)

**Esimerkki:** Pitkässä käämissä on $346$ kierrosta ja sen pituus on $43{,}1\,\text{cm}$. Kuinka suuri virta tarvitaan, jotta magneettivuon tiheys käämin sisällä on $2{,}95\,\text{mT}$?

**Vastaus:** 2,92 (yksikkö: A)

**Suomi** (Käämin magneettikenttä)

- Tilanne (labra): Pitkässä käämissä on ${{N}}$ kierrosta ja sen pituus on ${{l}}\,\text{cm}$.
- Kysymys: Kuinka suuri virta tarvitaan, jotta magneettivuon tiheys käämin sisällä on ${{B}}\,\text{mT}$?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $N={{N}}$, $l={{l}}\,\text{cm}$, $B={{B}}\,\text{mT}$, $\mu_0=4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}$. Kysytty: virta $I$.
- Ratkaisu 2: **Periaate.** Pitkän käämin sisällä magneettikenttä on lähes tasainen, ja sen voimakkuus riippuu virrasta ja kierroksista pituusyksikköä kohti.
- Ratkaisu 3: **Kaava.** $B=\mu_0\dfrac{N}{l}I\;\Rightarrow\; I=\dfrac{Bl}{\mu_0 N}$
- Ratkaisu 4: **Muunnokset.** $1\,\text{cm}=0{,}01\,\text{m}$ ja $1\,\text{mT}=0{,}001\,\text{T}$.
- Ratkaisu 5: **Sijoitus.** $I=\dfrac{ {{B}}\cdot0{,}001\,\text{T}\cdot{{l}}\cdot0{,}01\,\text{m}}{4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}\cdot{{N}}}$
- Ratkaisu 6: **Vastaus.** $I={{a}}\,\text{A}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Tällaisia virtoja saadaan koulun ja teollisuuden virtalähteistä.
- Virhepalaute virta-N-puuttuu (`B * l / mu / 100000`): Kierrosten lukumäärä kuuluu nimittäjään: mitä enemmän kierroksia, sitä pienempi virta riittää.
- Kuvan vaihtoteksti: Pitkä käämi: johdinta on kierretty sylinterin ympärille. Yläpuolella oleva jana merkitsee käämin pituutta, alanuoli virtaa ja käämin sisällä oleva nuoli magneettikenttää.

**English** (Magnetic field of a coil)

- Tilanne (labra): A long coil has ${{N}}$ turns and its length is ${{l}}\,\text{cm}$.
- Kysymys: What current is needed for the magnetic flux density inside the coil to be ${{B}}\,\text{mT}$?
- Ratkaisu 1: **Given and asked.** Given: $N={{N}}$, $l={{l}}\,\text{cm}$, $B={{B}}\,\text{mT}$, $\mu_0=4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}$. Asked: the current $I$.
- Ratkaisu 2: **Principle.** Inside a long coil the magnetic field is nearly uniform, and its strength depends on the current and the number of turns per unit length.
- Ratkaisu 3: **Formula.** $B=\mu_0\dfrac{N}{l}I\;\Rightarrow\; I=\dfrac{Bl}{\mu_0 N}$
- Ratkaisu 4: **Conversions.** $1\,\text{cm}=0.01\,\text{m}$ and $1\,\text{mT}=0.001\,\text{T}$.
- Ratkaisu 5: **Substitution.** $I=\dfrac{ {{B}}\cdot0.001\,\text{T}\cdot{{l}}\cdot0.01\,\text{m}}{4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}\cdot{{N}}}$
- Ratkaisu 6: **Answer.** $I={{a}}\,\text{A}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** School and industrial power supplies can deliver currents like this.
- Virhepalaute virta-N-puuttuu (`B * l / mu / 100000`): The number of turns belongs in the denominator: the more turns, the smaller the current needed.
- Kuvan vaihtoteksti: A long coil: a wire wound around a cylinder. The segment above marks the length of the coil, the lower arrow the current and the arrow inside the coil the magnetic field.

**Selkosuomi** (Käämin magneettikenttä)

- Tilanne (labra): Pitkässä käämissä on ${{N}}$ kierrosta ja sen pituus on ${{l}}\,\text{cm}$.
- Kysymys: Kuinka suuri virta tarvitaan, jotta magneettivuon tiheys käämin sisällä on ${{B}}\,\text{mT}$?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $N={{N}}$, $l={{l}}\,\text{cm}$, $B={{B}}\,\text{mT}$, $\mu_0=4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}$. Kysytty: virta $I$.
- Ratkaisu 2: **Periaate.** Pitkän käämin sisällä kenttä on lähes sama joka kohdassa. Se riippuu virrasta ja kierrosten määrästä metriä kohti.
- Ratkaisu 3: **Kaava.** $B=\mu_0\dfrac{N}{l}I\;\Rightarrow\; I=\dfrac{Bl}{\mu_0 N}$
- Ratkaisu 4: **Muunnokset.** $1\,\text{cm}=0{,}01\,\text{m}$ ja $1\,\text{mT}=0{,}001\,\text{T}$.
- Ratkaisu 5: **Laskeminen.** $I=\dfrac{ {{B}}\cdot0{,}001\,\text{T}\cdot{{l}}\cdot0{,}01\,\text{m}}{4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}\cdot{{N}}}$
- Ratkaisu 6: **Vastaus.** $I={{a}}\,\text{A}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Tällaisia virtoja saadaan koulun ja teollisuuden virtalähteistä.
- Virhepalaute virta-N-puuttuu (`B * l / mu / 100000`): Kierrosten lukumäärä kuuluu nimittäjään: mitä enemmän kierroksia, sitä pienempi virta riittää.
- Kuvan vaihtoteksti: Pitkä käämi. Yläpuolella oleva viiva näyttää käämin pituuden. Alanuoli näyttää virran ja sisällä oleva nuoli magneettikentän.

## 3. Kahden virtajohtimen välinen voima (fy7-4, `fy7-r-kaksi-johdinta`)

### voima

![voima](../../../assets/pics/fy7/fy7-4-wires.webp)

**Esimerkki:** Kahdessa pitkässä yhdensuuntaisessa virtakiskossa kulkevat virrat $5{,}31\,\text{A}$ ja $35{,}0\,\text{A}$. Kiskot ovat $2{,}12\,\text{cm}$:n päässä toisistaan. Kuinka suuri voima kohdistuu $4{,}81\,\text{m}$ pitkään osaan yhtä johdinta? Vastaa yksikössä $\text{mN}$.

**Vastaus:** 8,43 (yksikkö: mN)

**Suomi** (Kahden virtajohtimen välinen voima)

- Tilanne (kisko): Kahdessa pitkässä yhdensuuntaisessa virtakiskossa kulkevat virrat ${{i1}}\,\text{A}$ ja ${{i2}}\,\text{A}$. Kiskot ovat ${{d}}\,\text{cm}$:n päässä toisistaan.
- Tilanne (kaapeli): Kahdessa pitkässä yhdensuuntaisessa kaapelissa kulkevat virrat ${{i1}}\,\text{A}$ ja ${{i2}}\,\text{A}$. Kaapelien etäisyys on ${{d}}\,\text{cm}$.
- Kysymys: Kuinka suuri voima kohdistuu ${{l}}\,\text{m}$ pitkään osaan yhtä johdinta? Vastaa yksikössä $\text{mN}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $I_1={{i1}}\,\text{A}$, $I_2={{i2}}\,\text{A}$, $l={{l}}\,\text{m}$, $d={{d}}\,\text{cm}$, $\mu_0=4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}$. Kysytty: voiman suuruus $F$.
- Ratkaisu 2: **Periaate.** Toisen johtimen virta synnyttää magneettikentän, joka kohdistaa voiman toiseen johtimeen.
- Ratkaisu 3: **Kaava.** $F=\dfrac{\mu_0 I_1 I_2 l}{2\pi d}$
- Ratkaisu 4: **Muunnokset.** Etäisyys on senttimetreinä: $1\,\text{cm}=0{,}01\,\text{m}$.
- Ratkaisu 5: **Sijoitus.** $F=\dfrac{4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}}{2\pi}\cdot{{i1}}\,\text{A}\cdot{{i2}}\,\text{A}\cdot\dfrac{ {{l}}\,\text{m}}{ {{d}}\cdot0{,}01\,\text{m}}$
- Ratkaisu 6: **Vastaus.** $F={{a}}\,\text{mN}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Voima on enintään kymmeniä millinewtoneja, koska $\mu_0$ on hyvin pieni. Se kasvaa, kun virrat kasvavat tai johtimet lähestyvät toisiaan.
- Virhepalaute voima-l-puuttuu (`mu * i1 * i2 / (2 * 3.1416 * d) * 100000`): Tämä on voima metriä kohti. Kerro vielä johtimen pituudella.
- Virhepalaute voima-cm (`mu * i1 * i2 * l / (2 * 3.1416 * d) * 1000`): Muunna etäisyys senttimetreistä metreiksi ennen sijoitusta.
- Kuvan vaihtoteksti: Kaksi johdinta poikkileikkauksina kahdessa tapauksessa: samansuuntaiset virrat ja vastakkaissuuntaiset virrat. Ympyrä on toisen johtimen kenttäviiva, ja nuolet näyttävät kentän ja voimat.

**English** (Force between two current-carrying wires)

- Tilanne (kisko): Two long parallel busbars carry currents of ${{i1}}\,\text{A}$ and ${{i2}}\,\text{A}$. The bars are ${{d}}\,\text{cm}$ apart.
- Tilanne (kaapeli): Two long parallel cables carry currents of ${{i1}}\,\text{A}$ and ${{i2}}\,\text{A}$. The distance between the cables is ${{d}}\,\text{cm}$.
- Kysymys: How large is the force on a ${{l}}\,\text{m}$ long part of one wire? Answer in $\text{mN}$.
- Ratkaisu 1: **Given and asked.** Given: $I_1={{i1}}\,\text{A}$, $I_2={{i2}}\,\text{A}$, $l={{l}}\,\text{m}$, $d={{d}}\,\text{cm}$, $\mu_0=4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}$. Asked: the magnitude of the force $F$.
- Ratkaisu 2: **Principle.** The current in one wire creates a magnetic field, which exerts a force on the other wire.
- Ratkaisu 3: **Formula.** $F=\dfrac{\mu_0 I_1 I_2 l}{2\pi d}$
- Ratkaisu 4: **Conversions.** The distance is in centimetres: $1\,\text{cm}=0.01\,\text{m}$.
- Ratkaisu 5: **Substitution.** $F=\dfrac{4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}}{2\pi}\cdot{{i1}}\,\text{A}\cdot{{i2}}\,\text{A}\cdot\dfrac{ {{l}}\,\text{m}}{ {{d}}\cdot0.01\,\text{m}}$
- Ratkaisu 6: **Answer.** $F={{a}}\,\text{mN}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The force is at most tens of millinewtons because $\mu_0$ is very small. It grows when the currents increase or the wires come closer.
- Virhepalaute voima-l-puuttuu (`mu * i1 * i2 / (2 * 3.1416 * d) * 100000`): This is the force per metre. Multiply by the length of the wire as well.
- Virhepalaute voima-cm (`mu * i1 * i2 * l / (2 * 3.1416 * d) * 1000`): Convert the distance from centimetres to metres before substituting.
- Kuvan vaihtoteksti: Cross-sections of two wires in two cases: currents in the same direction and in opposite directions. The circle is a field line of one wire, and the arrows show the field and the forces.

**Selkosuomi** (Kahden virtajohtimen välinen voima)

- Tilanne (kisko): Kaksi pitkää virtakiskoa (paksua metallijohdinta) on rinnakkain. Niissä kulkevat virrat ${{i1}}\,\text{A}$ ja ${{i2}}\,\text{A}$. Kiskojen väli on ${{d}}\,\text{cm}$.
- Tilanne (kaapeli): Kaksi pitkää kaapelia on rinnakkain. Niissä kulkevat virrat ${{i1}}\,\text{A}$ ja ${{i2}}\,\text{A}$. Kaapelien väli on ${{d}}\,\text{cm}$.
- Kysymys: Kuinka suuri voima kohdistuu ${{l}}\,\text{m}$ pitkään osaan yhtä johdinta? Vastaa yksikössä $\text{mN}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $I_1={{i1}}\,\text{A}$, $I_2={{i2}}\,\text{A}$, $l={{l}}\,\text{m}$, $d={{d}}\,\text{cm}$, $\mu_0=4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}$. Kysytty: voiman suuruus $F$.
- Ratkaisu 2: **Periaate.** Toisen johtimen virta synnyttää magneettikentän, joka kohdistaa voiman toiseen johtimeen.
- Ratkaisu 3: **Kaava.** $F=\dfrac{\mu_0 I_1 I_2 l}{2\pi d}$
- Ratkaisu 4: **Muunnokset.** Etäisyys on senttimetreinä: $1\,\text{cm}=0{,}01\,\text{m}$.
- Ratkaisu 5: **Laskeminen.** $F=\dfrac{4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}}{2\pi}\cdot{{i1}}\,\text{A}\cdot{{i2}}\,\text{A}\cdot\dfrac{ {{l}}\,\text{m}}{ {{d}}\cdot0{,}01\,\text{m}}$
- Ratkaisu 6: **Vastaus.** $F={{a}}\,\text{mN}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Voima on pieni (enintään kymmeniä millinewtoneja), koska $\mu_0$ on hyvin pieni luku. Voima kasvaa, kun virta kasvaa tai johtimet ovat lähempänä.
- Virhepalaute voima-l-puuttuu (`mu * i1 * i2 / (2 * 3.1416 * d) * 100000`): Tämä on voima metriä kohti. Kerro vielä johtimen pituudella.
- Virhepalaute voima-cm (`mu * i1 * i2 * l / (2 * 3.1416 * d) * 1000`): Muunna etäisyys senttimetreistä metreiksi ennen sijoitusta.
- Kuvan vaihtoteksti: Kuvassa on kaksi johdinta päästä katsottuna. Vasemmalla virrat kulkevat samaan suuntaan, oikealla eri suuntiin. Ympyrä on magneettikentän kenttäviiva. Nuolet näyttävät kentän ja voimat.

### etaisyys

![etaisyys](../../../assets/pics/fy7/fy7-4-wires.webp)

**Esimerkki:** Kahdessa pitkässä yhdensuuntaisessa johtimessa kulkevat virrat $29{,}8\,\text{A}$ ja $48{,}3\,\text{A}$. Johtimen $5{,}36\,\text{m}$ pitkään osaan kohdistuu voima $7{,}44\,\text{mN}$. Kuinka kaukana toisistaan johtimet ovat? Vastaa yksikössä $\text{cm}$.

**Vastaus:** 20,7 (yksikkö: cm)

**Suomi** (Kahden virtajohtimen välinen voima)

- Tilanne (kaapeli): Kahdessa pitkässä yhdensuuntaisessa johtimessa kulkevat virrat ${{i1}}\,\text{A}$ ja ${{i2}}\,\text{A}$. Johtimen ${{l}}\,\text{m}$ pitkään osaan kohdistuu voima ${{F}}\,\text{mN}$.
- Kysymys: Kuinka kaukana toisistaan johtimet ovat? Vastaa yksikössä $\text{cm}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $I_1={{i1}}\,\text{A}$, $I_2={{i2}}\,\text{A}$, $l={{l}}\,\text{m}$, $F={{F}}\,\text{mN}$, $\mu_0=4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}$. Kysytty: johtimien etäisyys $d$.
- Ratkaisu 2: **Periaate.** Toisen johtimen virta synnyttää magneettikentän, joka kohdistaa voiman toiseen johtimeen.
- Ratkaisu 3: **Kaava.** $F=\dfrac{\mu_0 I_1 I_2 l}{2\pi d}\;\Rightarrow\; d=\dfrac{\mu_0 I_1 I_2 l}{2\pi F}$
- Ratkaisu 4: **Muunnokset.** Voima on millinewtoneina: $1\,\text{mN}=0{,}001\,\text{N}$. Tulos muunnetaan senttimetreiksi.
- Ratkaisu 5: **Sijoitus.** $d=\dfrac{4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}}{2\pi}\cdot{{i1}}\,\text{A}\cdot{{i2}}\,\text{A}\cdot\dfrac{ {{l}}\,\text{m}}{ {{F}}\cdot0{,}001\,\text{N}}$
- Ratkaisu 6: **Vastaus.** $d={{a}}\,\text{cm}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Etäisyys on enintään muutamia kymmeniä senttimetrejä. Pienempi voima tarkoittaisi suurempaa etäisyyttä.
- Virhepalaute etaisyys-kaanteinen (`2 * 3.1416 * F / (mu * i1 * i2 * l) / 10`): Ratkaise etäisyys ensin kirjaimilla: etäisyys on nimittäjässä, ja voima vaihtaa sen kanssa paikkaa.
- Kuvan vaihtoteksti: Kaksi johdinta poikkileikkauksina kahdessa tapauksessa: samansuuntaiset virrat ja vastakkaissuuntaiset virrat. Ympyrä on toisen johtimen kenttäviiva, ja nuolet näyttävät kentän ja voimat.

**English** (Force between two current-carrying wires)

- Tilanne (kaapeli): Two long parallel wires carry currents of ${{i1}}\,\text{A}$ and ${{i2}}\,\text{A}$. A ${{l}}\,\text{m}$ long part of a wire experiences a force of ${{F}}\,\text{mN}$.
- Kysymys: How far apart are the wires? Answer in $\text{cm}$.
- Ratkaisu 1: **Given and asked.** Given: $I_1={{i1}}\,\text{A}$, $I_2={{i2}}\,\text{A}$, $l={{l}}\,\text{m}$, $F={{F}}\,\text{mN}$, $\mu_0=4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}$. Asked: the distance $d$ between the wires.
- Ratkaisu 2: **Principle.** The current in one wire creates a magnetic field, which exerts a force on the other wire.
- Ratkaisu 3: **Formula.** $F=\dfrac{\mu_0 I_1 I_2 l}{2\pi d}\;\Rightarrow\; d=\dfrac{\mu_0 I_1 I_2 l}{2\pi F}$
- Ratkaisu 4: **Conversions.** The force is in millinewtons: $1\,\text{mN}=0.001\,\text{N}$. The result is converted to centimetres.
- Ratkaisu 5: **Substitution.** $d=\dfrac{4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}}{2\pi}\cdot{{i1}}\,\text{A}\cdot{{i2}}\,\text{A}\cdot\dfrac{ {{l}}\,\text{m}}{ {{F}}\cdot0.001\,\text{N}}$
- Ratkaisu 6: **Answer.** $d={{a}}\,\text{cm}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The distance is at most a few tens of centimetres. A smaller force would mean a larger distance.
- Virhepalaute etaisyys-kaanteinen (`2 * 3.1416 * F / (mu * i1 * i2 * l) / 10`): Solve the distance with symbols first: the distance is in the denominator and changes places with the force.
- Kuvan vaihtoteksti: Cross-sections of two wires in two cases: currents in the same direction and in opposite directions. The circle is a field line of one wire, and the arrows show the field and the forces.

**Selkosuomi** (Kahden virtajohtimen välinen voima)

- Tilanne (kaapeli): Kaksi pitkää johdinta on rinnakkain. Niissä kulkevat virrat ${{i1}}\,\text{A}$ ja ${{i2}}\,\text{A}$. Johtimen ${{l}}\,\text{m}$ pitkään osaan kohdistuu voima ${{F}}\,\text{mN}$.
- Kysymys: Kuinka kaukana toisistaan johtimet ovat? Vastaa yksikössä $\text{cm}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $I_1={{i1}}\,\text{A}$, $I_2={{i2}}\,\text{A}$, $l={{l}}\,\text{m}$, $F={{F}}\,\text{mN}$, $\mu_0=4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}$. Kysytty: johtimien etäisyys $d$.
- Ratkaisu 2: **Periaate.** Toisen johtimen virta synnyttää magneettikentän, joka kohdistaa voiman toiseen johtimeen.
- Ratkaisu 3: **Kaava.** $F=\dfrac{\mu_0 I_1 I_2 l}{2\pi d}\;\Rightarrow\; d=\dfrac{\mu_0 I_1 I_2 l}{2\pi F}$
- Ratkaisu 4: **Muunnokset.** Voima on millinewtoneina: $1\,\text{mN}=0{,}001\,\text{N}$. Tulos muunnetaan senttimetreiksi.
- Ratkaisu 5: **Laskeminen.** $d=\dfrac{4\pi\cdot10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}}{2\pi}\cdot{{i1}}\,\text{A}\cdot{{i2}}\,\text{A}\cdot\dfrac{ {{l}}\,\text{m}}{ {{F}}\cdot0{,}001\,\text{N}}$
- Ratkaisu 6: **Vastaus.** $d={{a}}\,\text{cm}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Etäisyys on enintään muutamia kymmeniä senttimetrejä. Pienempi voima tarkoittaisi suurempaa etäisyyttä.
- Virhepalaute etaisyys-kaanteinen (`2 * 3.1416 * F / (mu * i1 * i2 * l) / 10`): Ratkaise ensin kirjaimilla: $d$ ja $F$ vaihtavat paikkaa.
- Kuvan vaihtoteksti: Kuvassa on kaksi johdinta päästä katsottuna. Vasemmalla virrat kulkevat samaan suuntaan, oikealla eri suuntiin. Ympyrä on magneettikentän kenttäviiva. Nuolet näyttävät kentän ja voimat.

### suunta-sama

**Esimerkki:** Kahdessa yhdensuuntaisessa johtimessa virrat kulkevat samaan suuntaan. Vetävätkö johtimet toisiaan puoleensa vai hylkivätkö ne toisiaan?

**Oikea vastaus:** Vetävät toisiaan puoleensa.

**Suomi** (Kahden virtajohtimen välinen voima)

- Tilanne (koti): Kahdessa yhdensuuntaisessa johtimessa virrat kulkevat samaan suuntaan.
- Kysymys: Vetävätkö johtimet toisiaan puoleensa vai hylkivätkö ne toisiaan?
- Vaihtoehto veta: Vetävät toisiaan puoleensa.
- Vaihtoehto hylki: Hylkivät toisiaan.
- Vaihtoehto eivoimaa: Niiden välillä ei ole voimaa.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: virtojen suunnat. Kysytty: voiman suunta.
- Ratkaisu 2: **Periaate.** Johtimen virta synnyttää magneettikentän, ja kenttä kohdistaa voiman toiseen virralliseen johtimeen.
- Ratkaisu 3: **Sääntö.** Voiman suunta saadaan oikean käden säännöllä ensin kentälle ja sitten voimalle.
- Ratkaisu 4: **Muunnokset.** Ei tarvita.
- Ratkaisu 5: **Päättely.** Ensin kenttä: kun oikean käden peukalo osoittaa johtimen 1 virran suuntaan, kaartuvat sormet näyttävät kentän suunnan johtimen 2 kohdalla. Sitten voima: osoita peukalolla virran $I_2$ suuntaan ja muilla sormilla tätä kenttää. Voima osoittaa kämmenestä ulos, tässä kohti johdinta 1.
- Ratkaisu 6: **Vastaus.** Johtimet vetävät toisiaan puoleensa.
- Ratkaisu 7: **Järkevyys.** Kumpaankin johtimeen kohdistuu yhtä suuri ja vastakkaissuuntainen voima (voiman ja vastavoiman laki).

**English** (Force between two current-carrying wires)

- Tilanne (koti): In two parallel wires the currents flow in the same direction.
- Kysymys: Do the wires attract or repel each other?
- Vaihtoehto veta: They attract each other.
- Vaihtoehto hylki: They repel each other.
- Vaihtoehto eivoimaa: There is no force between them.
- Ratkaisu 1: **Given and asked.** Given: the directions of the currents. Asked: the direction of the force.
- Ratkaisu 2: **Principle.** The current in a wire creates a magnetic field, and the field exerts a force on the other current-carrying wire.
- Ratkaisu 3: **Rule.** The direction of the force follows from the right-hand rule, first for the field and then for the force.
- Ratkaisu 4: **Conversions.** Not needed.
- Ratkaisu 5: **Reasoning.** First the field: with the thumb of your right hand along the current in wire 1, your curled fingers show the direction of the field at wire 2. Then the force: point your thumb along $I_2$ and your other fingers along that field. The force points out of your palm, here towards wire 1.
- Ratkaisu 6: **Answer.** The wires attract each other.
- Ratkaisu 7: **Reasonableness.** Each wire experiences a force of the same size in the opposite direction (the law of action and reaction).

**Selkosuomi** (Kahden virtajohtimen välinen voima)

- Tilanne (koti): Kaksi johdinta on rinnakkain. Virrat kulkevat niissä samaan suuntaan.
- Kysymys: Vetävätkö johtimet toisiaan puoleensa vai hylkivätkö ne toisiaan?
- Vaihtoehto veta: Vetävät toisiaan puoleensa.
- Vaihtoehto hylki: Hylkivät toisiaan.
- Vaihtoehto eivoimaa: Johtimien välillä ei ole voimaa.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: virtojen suunnat. Kysytty: voiman suunta.
- Ratkaisu 2: **Periaate.** Johtimen virta synnyttää magneettikentän, ja kenttä kohdistaa voiman toiseen virralliseen johtimeen.
- Ratkaisu 3: **Sääntö.** Voiman suunta saadaan oikean käden säännöllä ensin kentälle ja sitten voimalle.
- Ratkaisu 4: **Muunnokset.** Ei tarvita.
- Ratkaisu 5: **Päättely.** Ensin kenttä: kun oikean käden peukalo osoittaa johtimen 1 virran suuntaan, kaartuvat sormet näyttävät kentän suunnan johtimen 2 kohdalla. Sitten voima: osoita peukalolla virran $I_2$ suuntaan ja muilla sormilla tätä kenttää. Voima osoittaa kämmenestä ulos, tässä kohti johdinta 1.
- Ratkaisu 6: **Vastaus.** Johtimet vetävät toisiaan puoleensa.
- Ratkaisu 7: **Onko järkevä?** Kummankin johtimen voima on yhtä suuri, mutta suunnat ovat vastakkaiset.

### suunta-vasta

**Esimerkki:** Kahdessa yhdensuuntaisessa johtimessa virrat kulkevat vastakkaisiin suuntiin. Vetävätkö johtimet toisiaan puoleensa vai hylkivätkö ne toisiaan?

**Oikea vastaus:** Hylkivät toisiaan.

**Suomi** (Kahden virtajohtimen välinen voima)

- Tilanne (koti): Kahdessa yhdensuuntaisessa johtimessa virrat kulkevat vastakkaisiin suuntiin.
- Kysymys: Vetävätkö johtimet toisiaan puoleensa vai hylkivätkö ne toisiaan?
- Vaihtoehto veta: Vetävät toisiaan puoleensa.
- Vaihtoehto hylki: Hylkivät toisiaan.
- Vaihtoehto eivoimaa: Niiden välillä ei ole voimaa.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: virtojen suunnat. Kysytty: voiman suunta.
- Ratkaisu 2: **Periaate.** Johtimen virta synnyttää magneettikentän, ja kenttä kohdistaa voiman toiseen virralliseen johtimeen.
- Ratkaisu 3: **Sääntö.** Voiman suunta saadaan oikean käden säännöllä ensin kentälle ja sitten voimalle.
- Ratkaisu 4: **Muunnokset.** Ei tarvita.
- Ratkaisu 5: **Päättely.** Ensin kenttä: kun oikean käden peukalo osoittaa johtimen 1 virran suuntaan, kaartuvat sormet näyttävät kentän suunnan johtimen 2 kohdalla. Sitten voima: osoita peukalolla virran $I_2$ suuntaan ja muilla sormilla tätä kenttää. Voima osoittaa kämmenestä ulos, tässä poispäin johtimesta 1.
- Ratkaisu 6: **Vastaus.** Johtimet hylkivät toisiaan.
- Ratkaisu 7: **Järkevyys.** Kumpaankin johtimeen kohdistuu yhtä suuri ja vastakkaissuuntainen voima (voiman ja vastavoiman laki).

**English** (Force between two current-carrying wires)

- Tilanne (koti): In two parallel wires the currents flow in opposite directions.
- Kysymys: Do the wires attract or repel each other?
- Vaihtoehto veta: They attract each other.
- Vaihtoehto hylki: They repel each other.
- Vaihtoehto eivoimaa: There is no force between them.
- Ratkaisu 1: **Given and asked.** Given: the directions of the currents. Asked: the direction of the force.
- Ratkaisu 2: **Principle.** The current in a wire creates a magnetic field, and the field exerts a force on the other current-carrying wire.
- Ratkaisu 3: **Rule.** The direction of the force follows from the right-hand rule, first for the field and then for the force.
- Ratkaisu 4: **Conversions.** Not needed.
- Ratkaisu 5: **Reasoning.** First the field: with the thumb of your right hand along the current in wire 1, your curled fingers show the direction of the field at wire 2. Then the force: point your thumb along $I_2$ and your other fingers along that field. The force points out of your palm, here away from wire 1.
- Ratkaisu 6: **Answer.** The wires repel each other.
- Ratkaisu 7: **Reasonableness.** Each wire experiences a force of the same size in the opposite direction (the law of action and reaction).

**Selkosuomi** (Kahden virtajohtimen välinen voima)

- Tilanne (koti): Kaksi johdinta on rinnakkain. Virrat kulkevat niissä eri suuntiin.
- Kysymys: Vetävätkö johtimet toisiaan puoleensa vai hylkivätkö ne toisiaan?
- Vaihtoehto veta: Vetävät toisiaan puoleensa.
- Vaihtoehto hylki: Hylkivät toisiaan.
- Vaihtoehto eivoimaa: Johtimien välillä ei ole voimaa.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: virtojen suunnat. Kysytty: voiman suunta.
- Ratkaisu 2: **Periaate.** Johtimen virta synnyttää magneettikentän, ja kenttä kohdistaa voiman toiseen virralliseen johtimeen.
- Ratkaisu 3: **Sääntö.** Voiman suunta saadaan oikean käden säännöllä ensin kentälle ja sitten voimalle.
- Ratkaisu 4: **Muunnokset.** Ei tarvita.
- Ratkaisu 5: **Päättely.** Ensin kenttä: kun oikean käden peukalo osoittaa johtimen 1 virran suuntaan, kaartuvat sormet näyttävät kentän suunnan johtimen 2 kohdalla. Sitten voima: osoita peukalolla virran $I_2$ suuntaan ja muilla sormilla tätä kenttää. Voima osoittaa kämmenestä ulos, tässä poispäin johtimesta 1.
- Ratkaisu 6: **Vastaus.** Johtimet hylkivät toisiaan.
- Ratkaisu 7: **Onko järkevä?** Kummankin johtimen voima on yhtä suuri, mutta suunnat ovat vastakkaiset.

## 4. Varatun hiukkasen ympyrärata (fy7-2, `fy7-r-ympyrarata`)

### sade

![sade](../../../assets/pics/fy7/fy7-2-circle-path.webp)

**Esimerkki:** Protoni liikkuu nopeudella $1530000\,\text{m/s}$ kohtisuorassa $0{,}0864\,\text{T}$:n magneettikenttää vastaan. Protonin massa on $1{,}673\cdot10^{-27}\,\text{kg}$ ja varaus $1{,}602\cdot10^{-19}\,\text{C}$. Mikä on protonin radan säde? Vastaa yksikössä $\text{cm}$.

**Vastaus:** 18,5 (yksikkö: cm)

**Suomi** (Varatun hiukkasen ympyrärata)

- Tilanne (kammio): Protoni liikkuu nopeudella ${{v}}\,\text{m/s}$ kohtisuorassa ${{B}}\,\text{T}$:n magneettikenttää vastaan. Protonin massa on $1{,}673\cdot10^{-27}\,\text{kg}$ ja varaus $1{,}602\cdot10^{-19}\,\text{C}$.
- Kysymys: Mikä on protonin radan säde? Vastaa yksikössä $\text{cm}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $v={{v}}\,\text{m/s}$, $B={{B}}\,\text{T}$, $m=1{,}673\cdot10^{-27}\,\text{kg}$, $q=1{,}602\cdot10^{-19}\,\text{C}$. Kysytty: radan säde $r$.
- Ratkaisu 2: **Periaate.** Magneettinen voima on kohtisuorassa nopeutta vastaan ja pitää protonin ympyräradalla. Voima aiheuttaa normaalikiihtyvyyden.
- Ratkaisu 3: **Kaava.** $qvB=m\dfrac{v^2}{r}\;\Rightarrow\; r=\dfrac{mv}{qB}$
- Ratkaisu 4: **Muunnokset.** Nopeus on jo yksikössä m/s. Tulos muunnetaan senttimetreiksi.
- Ratkaisu 5: **Sijoitus.** $r=\dfrac{1{,}673\cdot10^{-27}\,\text{kg}}{1{,}602\cdot10^{-19}\,\text{C}}\cdot\dfrac{ {{v}}\,\text{m/s}}{ {{B}}\,\text{T}}$
- Ratkaisu 6: **Vastaus.** $r={{a}}\,\text{cm}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Säde on senttimetrien tai kymmenien senttimetrien suuruusluokkaa, joten rata mahtuu tutkimuslaitteeseen. Nopeampi protoni kiertää suurempaa ympyrää.
- Virhepalaute sade-kaanteinen (`q * B / (m * v) * 100`): Säteen kaava on käännetty: nopea ja raskas hiukkanen kulkee suurella säteellä.
- Kuvan vaihtoteksti: Positiivinen hiukkanen kiertää ympyrärataa magneettikentässä, joka osoittaa kuvasta ulos. Siniset nuolet näyttävät nopeuden ja punaiset kohti keskipistettä osoittavan voiman.

**English** (Circular path of a charged particle)

- Tilanne (kammio): A proton moves at ${{v}}\,\text{m/s}$ perpendicular to a magnetic field of ${{B}}\,\text{T}$. The mass of a proton is $1.673\cdot10^{-27}\,\text{kg}$ and its charge $1.602\cdot10^{-19}\,\text{C}$.
- Kysymys: What is the radius of the proton's path? Answer in $\text{cm}$.
- Ratkaisu 1: **Given and asked.** Given: $v={{v}}\,\text{m/s}$, $B={{B}}\,\text{T}$, $m=1.673\cdot10^{-27}\,\text{kg}$, $q=1.602\cdot10^{-19}\,\text{C}$. Asked: the radius $r$ of the path.
- Ratkaisu 2: **Principle.** The magnetic force is perpendicular to the velocity and keeps the proton on a circle. The force causes the normal acceleration.
- Ratkaisu 3: **Formula.** $qvB=m\dfrac{v^2}{r}\;\Rightarrow\; r=\dfrac{mv}{qB}$
- Ratkaisu 4: **Conversions.** The speed is already in m/s. The result is converted to centimetres.
- Ratkaisu 5: **Substitution.** $r=\dfrac{1.673\cdot10^{-27}\,\text{kg}}{1.602\cdot10^{-19}\,\text{C}}\cdot\dfrac{ {{v}}\,\text{m/s}}{ {{B}}\,\text{T}}$
- Ratkaisu 6: **Answer.** $r={{a}}\,\text{cm}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The radius is centimetres or tens of centimetres, so the path fits in a research apparatus. A faster proton moves on a larger circle.
- Virhepalaute sade-kaanteinen (`q * B / (m * v) * 100`): The formula for the radius is upside down: a fast, heavy particle has a large radius.
- Kuvan vaihtoteksti: A positive particle moves in a circle in a magnetic field pointing out of the picture. Blue arrows show the velocity and red arrows the force towards the centre.

**Selkosuomi** (Varatun hiukkasen ympyrärata)

- Tilanne (kammio): Protoni liikkuu nopeudella ${{v}}\,\text{m/s}$ kohtisuorassa ${{B}}\,\text{T}$:n magneettikenttää vastaan. Protonin massa on $1{,}673\cdot10^{-27}\,\text{kg}$. Sen varaus on $1{,}602\cdot10^{-19}\,\text{C}$.
- Kysymys: Mikä on protonin radan säde? Vastaa yksikössä $\text{cm}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $v={{v}}\,\text{m/s}$, $B={{B}}\,\text{T}$, $m=1{,}673\cdot10^{-27}\,\text{kg}$, $q=1{,}602\cdot10^{-19}\,\text{C}$. Kysytty: radan säde $r$.
- Ratkaisu 2: **Periaate.** Magneettinen voima on kohtisuorassa nopeutta vastaan. Siksi protoni kiertää ympyrää.
- Ratkaisu 3: **Kaava.** $qvB=m\dfrac{v^2}{r}\;\Rightarrow\; r=\dfrac{mv}{qB}$
- Ratkaisu 4: **Muunnokset.** Nopeus on jo yksikössä m/s. Tulos muunnetaan senttimetreiksi.
- Ratkaisu 5: **Laskeminen.** $r=\dfrac{1{,}673\cdot10^{-27}\,\text{kg}}{1{,}602\cdot10^{-19}\,\text{C}}\cdot\dfrac{ {{v}}\,\text{m/s}}{ {{B}}\,\text{T}}$
- Ratkaisu 6: **Vastaus.** $r={{a}}\,\text{cm}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Rata mahtuu tutkimuslaitteeseen. Nopeampi protoni kiertää isompaa ympyrää.
- Virhepalaute sade-kaanteinen (`q * B / (m * v) * 100`): Osamäärä on väärin päin: nopealla ja raskaalla hiukkasella säde on suuri.
- Kuvan vaihtoteksti: Positiivinen hiukkanen kiertää ympyrää. Magneettikenttä osoittaa kuvasta ulos. Siniset nuolet näyttävät nopeuden, punaiset voiman kohti keskipistettä.

### nopeus

![nopeus](../../../assets/pics/fy7/fy7-2-circle-path.webp)

**Esimerkki:** Protonin radan säde $0{,}583\,\text{T}$:n magneettikentässä on $9{,}52\,\text{cm}$. Protonin massa on $1{,}673\cdot10^{-27}\,\text{kg}$ ja varaus $1{,}602\cdot10^{-19}\,\text{C}$. Mikä on protonin nopeus? Vastaa yksikössä $\text{m/s}$.

**Vastaus:** 5310000 (yksikkö: m/s)

**Suomi** (Varatun hiukkasen ympyrärata)

- Tilanne (kammio): Protonin radan säde ${{B}}\,\text{T}$:n magneettikentässä on ${{r}}\,\text{cm}$. Protonin massa on $1{,}673\cdot10^{-27}\,\text{kg}$ ja varaus $1{,}602\cdot10^{-19}\,\text{C}$.
- Kysymys: Mikä on protonin nopeus? Vastaa yksikössä $\text{m/s}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $r={{r}}\,\text{cm}$, $B={{B}}\,\text{T}$, $m=1{,}673\cdot10^{-27}\,\text{kg}$, $q=1{,}602\cdot10^{-19}\,\text{C}$. Kysytty: protonin nopeus $v$.
- Ratkaisu 2: **Periaate.** Magneettinen voima on kohtisuorassa nopeutta vastaan ja pitää protonin ympyräradalla. Voima aiheuttaa normaalikiihtyvyyden.
- Ratkaisu 3: **Kaava.** $qvB=m\dfrac{v^2}{r}\;\Rightarrow\; v=\dfrac{qBr}{m}$
- Ratkaisu 4: **Muunnokset.** Pituus on senttimetreinä: $1\,\text{cm}=0{,}01\,\text{m}$.
- Ratkaisu 5: **Sijoitus.** $v=\dfrac{1{,}602\cdot10^{-19}\,\text{C}}{1{,}673\cdot10^{-27}\,\text{kg}}\cdot{{B}}\,\text{T}\cdot{{r}}\cdot0{,}01\,\text{m}$
- Ratkaisu 6: **Vastaus.** $v={{a}}\,\text{m/s}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Nopeus on selvästi valon nopeutta pienempi, joten suhteellisuusteoriaa ei tarvita.
- Virhepalaute nopeus-cm (`q * B * r / m`): Muunna säde metreiksi ennen sijoitusta.
- Kuvan vaihtoteksti: Positiivinen hiukkanen kiertää ympyrärataa magneettikentässä, joka osoittaa kuvasta ulos. Siniset nuolet näyttävät nopeuden ja punaiset kohti keskipistettä osoittavan voiman.

**English** (Circular path of a charged particle)

- Tilanne (kammio): In a magnetic field of ${{B}}\,\text{T}$ the radius of a proton's path is ${{r}}\,\text{cm}$. The mass of a proton is $1.673\cdot10^{-27}\,\text{kg}$ and its charge $1.602\cdot10^{-19}\,\text{C}$.
- Kysymys: What is the speed of the proton? Answer in $\text{m/s}$.
- Ratkaisu 1: **Given and asked.** Given: $r={{r}}\,\text{cm}$, $B={{B}}\,\text{T}$, $m=1.673\cdot10^{-27}\,\text{kg}$, $q=1.602\cdot10^{-19}\,\text{C}$. Asked: the speed $v$ of the proton.
- Ratkaisu 2: **Principle.** The magnetic force is perpendicular to the velocity and keeps the proton on a circle. The force causes the normal acceleration.
- Ratkaisu 3: **Formula.** $qvB=m\dfrac{v^2}{r}\;\Rightarrow\; v=\dfrac{qBr}{m}$
- Ratkaisu 4: **Conversions.** The length is in centimetres: $1\,\text{cm}=0.01\,\text{m}$.
- Ratkaisu 5: **Substitution.** $v=\dfrac{1.602\cdot10^{-19}\,\text{C}}{1.673\cdot10^{-27}\,\text{kg}}\cdot{{B}}\,\text{T}\cdot{{r}}\cdot0.01\,\text{m}$
- Ratkaisu 6: **Answer.** $v={{a}}\,\text{m/s}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The speed is well below the speed of light, so relativity is not needed.
- Virhepalaute nopeus-cm (`q * B * r / m`): Convert the radius to metres before substituting.
- Kuvan vaihtoteksti: A positive particle moves in a circle in a magnetic field pointing out of the picture. Blue arrows show the velocity and red arrows the force towards the centre.

**Selkosuomi** (Varatun hiukkasen ympyrärata)

- Tilanne (kammio): Protonin radan säde ${{B}}\,\text{T}$:n magneettikentässä on ${{r}}\,\text{cm}$. Protonin massa on $1{,}673\cdot10^{-27}\,\text{kg}$. Sen varaus on $1{,}602\cdot10^{-19}\,\text{C}$.
- Kysymys: Mikä on protonin nopeus? Vastaa yksikössä $\text{m/s}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $r={{r}}\,\text{cm}$, $B={{B}}\,\text{T}$, $m=1{,}673\cdot10^{-27}\,\text{kg}$, $q=1{,}602\cdot10^{-19}\,\text{C}$. Kysytty: protonin nopeus $v$.
- Ratkaisu 2: **Periaate.** Magneettinen voima on kohtisuorassa nopeutta vastaan. Siksi protoni kiertää ympyrää.
- Ratkaisu 3: **Kaava.** $qvB=m\dfrac{v^2}{r}\;\Rightarrow\; v=\dfrac{qBr}{m}$
- Ratkaisu 4: **Muunnokset.** Pituus on senttimetreinä: $1\,\text{cm}=0{,}01\,\text{m}$.
- Ratkaisu 5: **Laskeminen.** $v=\dfrac{1{,}602\cdot10^{-19}\,\text{C}}{1{,}673\cdot10^{-27}\,\text{kg}}\cdot{{B}}\,\text{T}\cdot{{r}}\cdot0{,}01\,\text{m}$
- Ratkaisu 6: **Vastaus.** $v={{a}}\,\text{m/s}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Nopeus on selvästi valon nopeutta pienempi, joten suhteellisuusteoriaa ei tarvita.
- Virhepalaute nopeus-cm (`q * B * r / m`): Muunna säde metreiksi ennen sijoitusta.
- Kuvan vaihtoteksti: Positiivinen hiukkanen kiertää ympyrää. Magneettikenttä osoittaa kuvasta ulos. Siniset nuolet näyttävät nopeuden, punaiset voiman kohti keskipistettä.

### kentta

![kentta](../../../assets/pics/fy7/fy7-2-circle-path.webp)

**Esimerkki:** Protoni halutaan ohjata $5{,}51\,\text{cm}$:n säteiselle ympyräradalle. Sen nopeus on $1280000\,\text{m/s}$. Protonin massa on $1{,}673\cdot10^{-27}\,\text{kg}$ ja varaus $1{,}602\cdot10^{-19}\,\text{C}$. Kuinka suuri magneettivuon tiheys tarvitaan?

**Vastaus:** 0,243 (yksikkö: T)

**Suomi** (Varatun hiukkasen ympyrärata)

- Tilanne (kammio): Protoni halutaan ohjata ${{r}}\,\text{cm}$:n säteiselle ympyräradalle. Sen nopeus on ${{v}}\,\text{m/s}$. Protonin massa on $1{,}673\cdot10^{-27}\,\text{kg}$ ja varaus $1{,}602\cdot10^{-19}\,\text{C}$.
- Kysymys: Kuinka suuri magneettivuon tiheys tarvitaan?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $r={{r}}\,\text{cm}$, $v={{v}}\,\text{m/s}$, $m=1{,}673\cdot10^{-27}\,\text{kg}$, $q=1{,}602\cdot10^{-19}\,\text{C}$. Kysytty: magneettivuon tiheys $B$.
- Ratkaisu 2: **Periaate.** Magneettinen voima on kohtisuorassa nopeutta vastaan ja pitää protonin ympyräradalla. Voima aiheuttaa normaalikiihtyvyyden.
- Ratkaisu 3: **Kaava.** $qvB=m\dfrac{v^2}{r}\;\Rightarrow\; B=\dfrac{mv}{qr}$
- Ratkaisu 4: **Muunnokset.** Pituus on senttimetreinä: $1\,\text{cm}=0{,}01\,\text{m}$.
- Ratkaisu 5: **Sijoitus.** $B=\dfrac{1{,}673\cdot10^{-27}\,\text{kg}}{1{,}602\cdot10^{-19}\,\text{C}}\cdot\dfrac{ {{v}}\,\text{m/s}}{ {{r}}\cdot0{,}01\,\text{m}}$
- Ratkaisu 6: **Vastaus.** $B={{a}}\,\text{T}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Tällainen kenttä saadaan aikaan sähkömagneetilla.
- Virhepalaute kentta-cm (`m * v / (q * r)`): Muunna säde metreiksi ennen sijoitusta.
- Kuvan vaihtoteksti: Positiivinen hiukkanen kiertää ympyrärataa magneettikentässä, joka osoittaa kuvasta ulos. Siniset nuolet näyttävät nopeuden ja punaiset kohti keskipistettä osoittavan voiman.

**English** (Circular path of a charged particle)

- Tilanne (kammio): A proton is to be steered onto a circle of radius ${{r}}\,\text{cm}$. Its speed is ${{v}}\,\text{m/s}$. The mass of a proton is $1.673\cdot10^{-27}\,\text{kg}$ and its charge $1.602\cdot10^{-19}\,\text{C}$.
- Kysymys: What magnetic flux density is needed?
- Ratkaisu 1: **Given and asked.** Given: $r={{r}}\,\text{cm}$, $v={{v}}\,\text{m/s}$, $m=1.673\cdot10^{-27}\,\text{kg}$, $q=1.602\cdot10^{-19}\,\text{C}$. Asked: the magnetic flux density $B$.
- Ratkaisu 2: **Principle.** The magnetic force is perpendicular to the velocity and keeps the proton on a circle. The force causes the normal acceleration.
- Ratkaisu 3: **Formula.** $qvB=m\dfrac{v^2}{r}\;\Rightarrow\; B=\dfrac{mv}{qr}$
- Ratkaisu 4: **Conversions.** The length is in centimetres: $1\,\text{cm}=0.01\,\text{m}$.
- Ratkaisu 5: **Substitution.** $B=\dfrac{1.673\cdot10^{-27}\,\text{kg}}{1.602\cdot10^{-19}\,\text{C}}\cdot\dfrac{ {{v}}\,\text{m/s}}{ {{r}}\cdot0.01\,\text{m}}$
- Ratkaisu 6: **Answer.** $B={{a}}\,\text{T}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** Such a field can be produced with an electromagnet.
- Virhepalaute kentta-cm (`m * v / (q * r)`): Convert the radius to metres before substituting.
- Kuvan vaihtoteksti: A positive particle moves in a circle in a magnetic field pointing out of the picture. Blue arrows show the velocity and red arrows the force towards the centre.

**Selkosuomi** (Varatun hiukkasen ympyrärata)

- Tilanne (kammio): Protoni halutaan ohjata ${{r}}\,\text{cm}$:n säteiselle ympyräradalle. Sen nopeus on ${{v}}\,\text{m/s}$. Protonin massa on $1{,}673\cdot10^{-27}\,\text{kg}$. Sen varaus on $1{,}602\cdot10^{-19}\,\text{C}$.
- Kysymys: Kuinka suuri magneettivuon tiheys tarvitaan?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $r={{r}}\,\text{cm}$, $v={{v}}\,\text{m/s}$, $m=1{,}673\cdot10^{-27}\,\text{kg}$, $q=1{,}602\cdot10^{-19}\,\text{C}$. Kysytty: magneettivuon tiheys $B$.
- Ratkaisu 2: **Periaate.** Magneettinen voima on kohtisuorassa nopeutta vastaan. Siksi protoni kiertää ympyrää.
- Ratkaisu 3: **Kaava.** $qvB=m\dfrac{v^2}{r}\;\Rightarrow\; B=\dfrac{mv}{qr}$
- Ratkaisu 4: **Muunnokset.** Pituus on senttimetreinä: $1\,\text{cm}=0{,}01\,\text{m}$.
- Ratkaisu 5: **Laskeminen.** $B=\dfrac{1{,}673\cdot10^{-27}\,\text{kg}}{1{,}602\cdot10^{-19}\,\text{C}}\cdot\dfrac{ {{v}}\,\text{m/s}}{ {{r}}\cdot0{,}01\,\text{m}}$
- Ratkaisu 6: **Vastaus.** $B={{a}}\,\text{T}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Tällainen kenttä saadaan aikaan sähkömagneetilla.
- Virhepalaute kentta-cm (`m * v / (q * r)`): Muunna säde metreiksi ennen sijoitusta.
- Kuvan vaihtoteksti: Positiivinen hiukkanen kiertää ympyrää. Magneettikenttä osoittaa kuvasta ulos. Siniset nuolet näyttävät nopeuden, punaiset voiman kohti keskipistettä.

## 5. Nopeusvalitsin (fy7-2, `fy7-r-nopeusvalitsin`)

### nopeus

![nopeus](../../../assets/pics/fy7/fy7-2-spectrometer.webp)

**Esimerkki:** Nopeusvalitsimessa sähkökentän voimakkuus on $43{,}5\,\text{kV/m}$ ja magneettivuon tiheys $0{,}150\,\text{T}$. Millä nopeudella hiukkaset kulkevat suoraan läpi? Vastaa yksikössä $\text{km/s}$.

**Vastaus:** 290 (yksikkö: km/s)

**Suomi** (Nopeusvalitsin)

- Tilanne (laite): Nopeusvalitsimessa sähkökentän voimakkuus on ${{e}}\,\text{kV/m}$ ja magneettivuon tiheys ${{B}}\,\text{T}$.
- Kysymys: Millä nopeudella hiukkaset kulkevat suoraan läpi? Vastaa yksikössä $\text{km/s}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $E={{e}}\,\text{kV/m}$, $B={{B}}\,\text{T}$. Kysytty: nopeus $v$.
- Ratkaisu 2: **Periaate.** Suoraan läpi kulkevaan hiukkaseen kohdistuvat sähköinen ja magneettinen voima ovat yhtä suuret ja vastakkaiset.
- Ratkaisu 3: **Kaava.** $qE=qvB\;\Rightarrow\; v=\dfrac{E}{B}$
- Ratkaisu 4: **Muunnokset.** $1\,\text{kV/m}=1000\,\text{V/m}$, ja tulos muunnetaan kilometreiksi sekunnissa.
- Ratkaisu 5: **Sijoitus.** $v=\dfrac{ {{e}}\cdot1000\,\text{V/m}}{ {{B}}\,\text{T}}$
- Ratkaisu 6: **Vastaus.** $v={{a}}\,\text{km/s}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Varaus supistuu pois, eikä massa esiinny yhtälössä: valitsin valitsee hiukkaset vain nopeuden mukaan.
- Virhepalaute nopeus-tulo (`e * B`): Voimien tasapainosta nopeus on kenttien osamäärä, ei tulo.
- Kuvan vaihtoteksti: Massaspektrometri. Vasemmalla nopeusvalitsin: levyjen välissä sähkökenttä ylöspäin ja magneettikenttä kuvasta ulos. Oikealla magneettikenttä taivuttaa hiukkaset puoliympyröille.

**English** (Velocity selector)

- Tilanne (laite): In a velocity selector the electric field strength is ${{e}}\,\text{kV/m}$ and the magnetic flux density ${{B}}\,\text{T}$.
- Kysymys: At what speed do particles pass straight through? Answer in $\text{km/s}$.
- Ratkaisu 1: **Given and asked.** Given: $E={{e}}\,\text{kV/m}$, $B={{B}}\,\text{T}$. Asked: the speed $v$.
- Ratkaisu 2: **Principle.** For a particle passing straight through, the electric and magnetic forces are equal and opposite.
- Ratkaisu 3: **Formula.** $qE=qvB\;\Rightarrow\; v=\dfrac{E}{B}$
- Ratkaisu 4: **Conversions.** $1\,\text{kV/m}=1000\,\text{V/m}$, and the result is converted to kilometres per second.
- Ratkaisu 5: **Substitution.** $v=\dfrac{ {{e}}\cdot1000\,\text{V/m}}{ {{B}}\,\text{T}}$
- Ratkaisu 6: **Answer.** $v={{a}}\,\text{km/s}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The charge cancels and the mass does not appear in the equation: the selector picks particles by speed only.
- Virhepalaute nopeus-tulo (`e * B`): From the balance of forces the speed is the quotient of the fields, not their product.
- Kuvan vaihtoteksti: A mass spectrometer. On the left a velocity selector: between the plates an electric field upwards and a magnetic field out of the picture. On the right a magnetic field bends the particles into semicircles.

**Selkosuomi** (Nopeusvalitsin)

- Tilanne (laite): Nopeusvalitsimessa sähkökentän voimakkuus on ${{e}}\,\text{kV/m}$ ja magneettivuon tiheys ${{B}}\,\text{T}$.
- Kysymys: Millä nopeudella hiukkaset kulkevat suoraan läpi? Vastaa yksikössä $\text{km/s}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $E={{e}}\,\text{kV/m}$, $B={{B}}\,\text{T}$. Kysytty: nopeus $v$.
- Ratkaisu 2: **Periaate.** Suoraan kulkevalla hiukkasella sähköinen ja magneettinen voima ovat yhtä suuret ja vastakkaiset.
- Ratkaisu 3: **Kaava.** $qE=qvB\;\Rightarrow\; v=\dfrac{E}{B}$
- Ratkaisu 4: **Muunnokset.** $1\,\text{kV/m}=1000\,\text{V/m}$, ja tulos muunnetaan kilometreiksi sekunnissa.
- Ratkaisu 5: **Laskeminen.** $v=\dfrac{ {{e}}\cdot1000\,\text{V/m}}{ {{B}}\,\text{T}}$
- Ratkaisu 6: **Vastaus.** $v={{a}}\,\text{km/s}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Varaus supistuu pois, eikä massa ole yhtälössä. Valitsin valitsee hiukkaset vain nopeuden mukaan.
- Virhepalaute nopeus-tulo (`e * B`): Nopeus on kenttien osamäärä, ei tulo.
- Kuvan vaihtoteksti: Massaspektrometri. Vasemmalla on nopeusvalitsin: sähkökenttä ylöspäin ja magneettikenttä kuvasta ulos. Oikealla hiukkaset kaartuvat puoliympyröiksi.

### sahkokentta

![sahkokentta](../../../assets/pics/fy7/fy7-2-spectrometer.webp)

**Esimerkki:** Nopeusvalitsimen magneettivuon tiheys on $0{,}0884\,\text{T}$. Kuinka suuri sähkökentän voimakkuus tarvitaan, jotta nopeudella $651\,\text{km/s}$ liikkuvat hiukkaset kulkevat suoraan? Vastaa yksikössä $\text{kV/m}$.

**Vastaus:** 57,5 (yksikkö: kV/m)

**Suomi** (Nopeusvalitsin)

- Tilanne (laite): Nopeusvalitsimen magneettivuon tiheys on ${{B}}\,\text{T}$.
- Kysymys: Kuinka suuri sähkökentän voimakkuus tarvitaan, jotta nopeudella ${{v}}\,\text{km/s}$ liikkuvat hiukkaset kulkevat suoraan? Vastaa yksikössä $\text{kV/m}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $v={{v}}\,\text{km/s}$, $B={{B}}\,\text{T}$. Kysytty: sähkökentän voimakkuus $E$.
- Ratkaisu 2: **Periaate.** Suoraan läpi kulkevaan hiukkaseen kohdistuvat sähköinen ja magneettinen voima ovat yhtä suuret ja vastakkaiset.
- Ratkaisu 3: **Kaava.** $qE=qvB\;\Rightarrow\; E=vB$
- Ratkaisu 4: **Muunnokset.** $1\,\text{km/s}=1000\,\text{m/s}$, ja tulos muunnetaan yksikköön $\text{kV/m}$.
- Ratkaisu 5: **Sijoitus.** $E={{v}}\cdot1000\,\text{m/s}\cdot{{B}}\,\text{T}$
- Ratkaisu 6: **Vastaus.** $E={{a}}\,\text{kV/m}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Nopeammat hiukkaset tarvitsevat vahvemman sähkökentän.
- Virhepalaute sahkokentta-osamaara (`v / B`): Voimien tasapainosta sähkökenttä on nopeuden ja magneettivuon tiheyden tulo.
- Kuvan vaihtoteksti: Massaspektrometri. Vasemmalla nopeusvalitsin: levyjen välissä sähkökenttä ylöspäin ja magneettikenttä kuvasta ulos. Oikealla magneettikenttä taivuttaa hiukkaset puoliympyröille.

**English** (Velocity selector)

- Tilanne (laite): The magnetic flux density of a velocity selector is ${{B}}\,\text{T}$.
- Kysymys: What electric field strength is needed for particles moving at ${{v}}\,\text{km/s}$ to go straight? Answer in $\text{kV/m}$.
- Ratkaisu 1: **Given and asked.** Given: $v={{v}}\,\text{km/s}$, $B={{B}}\,\text{T}$. Asked: the electric field strength $E$.
- Ratkaisu 2: **Principle.** For a particle passing straight through, the electric and magnetic forces are equal and opposite.
- Ratkaisu 3: **Formula.** $qE=qvB\;\Rightarrow\; E=vB$
- Ratkaisu 4: **Conversions.** $1\,\text{km/s}=1000\,\text{m/s}$, and the result is converted to $\text{kV/m}$.
- Ratkaisu 5: **Substitution.** $E={{v}}\cdot1000\,\text{m/s}\cdot{{B}}\,\text{T}$
- Ratkaisu 6: **Answer.** $E={{a}}\,\text{kV/m}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** Faster particles need a stronger electric field.
- Virhepalaute sahkokentta-osamaara (`v / B`): From the balance of forces the electric field is the product of speed and magnetic flux density.
- Kuvan vaihtoteksti: A mass spectrometer. On the left a velocity selector: between the plates an electric field upwards and a magnetic field out of the picture. On the right a magnetic field bends the particles into semicircles.

**Selkosuomi** (Nopeusvalitsin)

- Tilanne (laite): Nopeusvalitsimen magneettivuon tiheys on ${{B}}\,\text{T}$.
- Kysymys: Kuinka suuri sähkökentän voimakkuus tarvitaan, jotta nopeudella ${{v}}\,\text{km/s}$ liikkuvat hiukkaset kulkevat suoraan? Vastaa yksikössä $\text{kV/m}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $v={{v}}\,\text{km/s}$, $B={{B}}\,\text{T}$. Kysytty: sähkökentän voimakkuus $E$.
- Ratkaisu 2: **Periaate.** Suoraan kulkevalla hiukkasella sähköinen ja magneettinen voima ovat yhtä suuret ja vastakkaiset.
- Ratkaisu 3: **Kaava.** $qE=qvB\;\Rightarrow\; E=vB$
- Ratkaisu 4: **Muunnokset.** $1\,\text{km/s}=1000\,\text{m/s}$, ja tulos muunnetaan yksikköön $\text{kV/m}$.
- Ratkaisu 5: **Laskeminen.** $E={{v}}\cdot1000\,\text{m/s}\cdot{{B}}\,\text{T}$
- Ratkaisu 6: **Vastaus.** $E={{a}}\,\text{kV/m}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Nopeammat hiukkaset tarvitsevat vahvemman sähkökentän.
- Virhepalaute sahkokentta-osamaara (`v / B`): Voimien tasapainosta sähkökenttä on nopeuden ja magneettivuon tiheyden tulo.
- Kuvan vaihtoteksti: Massaspektrometri. Vasemmalla on nopeusvalitsin: sähkökenttä ylöspäin ja magneettikenttä kuvasta ulos. Oikealla hiukkaset kaartuvat puoliympyröiksi.

## 6. Induktiojännite vuon kuvaajasta (fy7-5, `fy7-r-vuokuvaaja`)

### nouseva

![nouseva](../../../assets/pics/fy7/fy7-rutiini-vuo.png)

**Esimerkki:** Kuvaaja näyttää yhden kierroksen läpi kulkevan magneettivuon. Käämissä on $532$ kierrosta. Kuinka suuri induktiojännite käämiin indusoituu aikavälillä $0$–$400\,\text{ms}$? Vastaa yksikössä $\text{V}$.

**Vastaus:** 16 (yksikkö: V)

**Suomi** (Induktiojännite vuon kuvaajasta)

- Tilanne (kela): Kuvaaja näyttää yhden kierroksen läpi kulkevan magneettivuon. Käämissä on ${{N}}$ kierrosta.
- Kysymys: Kuinka suuri induktiojännite käämiin indusoituu aikavälillä $0$–$400\,\text{ms}$? Vastaa yksikössä $\text{V}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $N={{N}}$, kuvaaja $\Phi(t)$. Kysytty: induktiojännitteen suuruus $e$.
- Ratkaisu 2: **Periaate.** Induktiolain mukaan jännite on kierrosten lukumäärä kertaa vuon muutos jaettuna ajalla. Kuvaajasta luetaan vuon muutos ja aika.
- Ratkaisu 3: **Kaava.** $e=N\dfrac{|\Delta\Phi|}{\Delta t}$
- Ratkaisu 4: **Muunnokset.** Kuvaajasta: $|\Delta\Phi|=12\,\text{mWb}=0{,}012\,\text{Wb}$ ja $\Delta t=0{,}40\,\text{s}$.
- Ratkaisu 5: **Sijoitus.** $e={{N}}\cdot\dfrac{0{,}012\,\text{Wb}}{0{,}40\,\text{s}}$
- Ratkaisu 6: **Vastaus.** $e={{a}}\,\text{V}$. Kuvaajasta luetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Mitä jyrkempi kuvaaja, sitä suurempi jännite. Vaakasuoralla osalla jännite on nolla.
- Virhepalaute nouseva-N-puuttuu (`dF / dt / 1000`): Kierroksia on monta: kerro yhden kierroksen jännite kierrosten lukumäärällä.
- Virhepalaute nouseva-koko-aika (`N * dF / dtk / 1000`): Käytä vain kysytyn aikavälin pituutta, älä koko kuvaajan aikaa.
- Kuvan vaihtoteksti: Kuvaaja: magneettivuo ajan funktiona. Vuo kasvaa tasaisesti nollasta arvoon 12 mWb aikavälillä 0–400 ms, pysyy 12 mWb:ssä aikavälillä 400–600 ms ja pienenee tasaisesti nollaan aikavälillä 600–800 ms.

**English** (Induced voltage from a flux graph)

- Tilanne (kela): The graph shows the magnetic flux through one turn. The coil has ${{N}}$ turns.
- Kysymys: How large is the voltage induced in the coil between $0$ and $400\,\text{ms}$? Answer in $\text{V}$.
- Ratkaisu 1: **Given and asked.** Given: $N={{N}}$, the graph $\Phi(t)$. Asked: the magnitude of the induced voltage $e$.
- Ratkaisu 2: **Principle.** By the law of induction the voltage is the number of turns times the change of flux divided by the time. The change of flux and the time are read from the graph.
- Ratkaisu 3: **Formula.** $e=N\dfrac{|\Delta\Phi|}{\Delta t}$
- Ratkaisu 4: **Conversions.** From the graph: $|\Delta\Phi|=12\,\text{mWb}=0.012\,\text{Wb}$ and $\Delta t=0.40\,\text{s}$.
- Ratkaisu 5: **Substitution.** $e={{N}}\cdot\dfrac{0.012\,\text{Wb}}{0.40\,\text{s}}$
- Ratkaisu 6: **Answer.** $e={{a}}\,\text{V}$. The values read from the graph have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The steeper the graph, the larger the voltage. On the horizontal part the voltage is zero.
- Virhepalaute nouseva-N-puuttuu (`dF / dt / 1000`): There are many turns: multiply the voltage of one turn by the number of turns.
- Virhepalaute nouseva-koko-aika (`N * dF / dtk / 1000`): Use only the length of the asked time interval, not the time of the whole graph.
- Kuvan vaihtoteksti: Graph of magnetic flux against time. The flux rises uniformly from zero to 12 mWb between 0 and 400 ms, stays at 12 mWb between 400 and 600 ms and falls uniformly to zero between 600 and 800 ms.

**Selkosuomi** (Induktiojännite vuon kuvaajasta)

- Tilanne (kela): Kuvaaja näyttää magneettivuon yhden kierroksen läpi. Käämissä on ${{N}}$ kierrosta.
- Kysymys: Kuinka suuri induktiojännite käämiin indusoituu aikavälillä $0$–$400\,\text{ms}$? Vastaa yksikössä $\text{V}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $N={{N}}$, kuvaaja $\Phi(t)$. Kysytty: induktiojännitteen suuruus $e$.
- Ratkaisu 2: **Periaate.** Induktiolaki: jännite on kierrosten määrä kertaa vuon muutos jaettuna ajalla. Lue kuvaajasta vuon muutos ja aika.
- Ratkaisu 3: **Kaava.** $e=N\dfrac{|\Delta\Phi|}{\Delta t}$
- Ratkaisu 4: **Muunnokset.** Kuvaajasta: $|\Delta\Phi|=12\,\text{mWb}=0{,}012\,\text{Wb}$ ja $\Delta t=0{,}40\,\text{s}$.
- Ratkaisu 5: **Laskeminen.** $e={{N}}\cdot\dfrac{0{,}012\,\text{Wb}}{0{,}40\,\text{s}}$
- Ratkaisu 6: **Vastaus.** $e={{a}}\,\text{V}$. Kuvaajasta luetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Jyrkkä kuvaaja tarkoittaa suurta jännitettä. Vaakasuoralla osalla jännite on nolla.
- Virhepalaute nouseva-N-puuttuu (`dF / dt / 1000`): Kierroksia on monta: kerro yhden kierroksen jännite kierrosten lukumäärällä.
- Virhepalaute nouseva-koko-aika (`N * dF / dtk / 1000`): Käytä vain kysytyn välin aikaa, älä koko kuvaajan aikaa.
- Kuvan vaihtoteksti: Kuvaaja näyttää magneettivuon ajan funktiona. Välillä 0–400 ms vuo kasvaa nollasta arvoon 12 mWb. Välillä 400–600 ms vuo on 12 mWb. Välillä 600–800 ms vuo pienenee nollaan.

### laskeva

![laskeva](../../../assets/pics/fy7/fy7-rutiini-vuo.png)

**Esimerkki:** Kuvaaja näyttää yhden kierroksen läpi kulkevan magneettivuon. Käämissä on $508$ kierrosta. Kuinka suuri induktiojännite käämiin indusoituu aikavälillä $600$–$800\,\text{ms}$? Vastaa yksikössä $\text{V}$.

**Vastaus:** 30 (yksikkö: V)

**Suomi** (Induktiojännite vuon kuvaajasta)

- Tilanne (kela): Kuvaaja näyttää yhden kierroksen läpi kulkevan magneettivuon. Käämissä on ${{N}}$ kierrosta.
- Kysymys: Kuinka suuri induktiojännite käämiin indusoituu aikavälillä $600$–$800\,\text{ms}$? Vastaa yksikössä $\text{V}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $N={{N}}$, kuvaaja $\Phi(t)$. Kysytty: induktiojännitteen suuruus $e$.
- Ratkaisu 2: **Periaate.** Induktiolain mukaan jännite on kierrosten lukumäärä kertaa vuon muutos jaettuna ajalla. Kuvaajasta luetaan vuon muutos ja aika.
- Ratkaisu 3: **Kaava.** $e=N\dfrac{|\Delta\Phi|}{\Delta t}$
- Ratkaisu 4: **Muunnokset.** Kuvaajasta: $|\Delta\Phi|=12\,\text{mWb}=0{,}012\,\text{Wb}$ ja $\Delta t=0{,}20\,\text{s}$.
- Ratkaisu 5: **Sijoitus.** $e={{N}}\cdot\dfrac{0{,}012\,\text{Wb}}{0{,}20\,\text{s}}$
- Ratkaisu 6: **Vastaus.** $e={{a}}\,\text{V}$. Kuvaajasta luetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Mitä jyrkempi kuvaaja, sitä suurempi jännite. Vaakasuoralla osalla jännite on nolla.
- Virhepalaute laskeva-N-puuttuu (`dF / dt / 1000`): Kierroksia on monta: kerro yhden kierroksen jännite kierrosten lukumäärällä.
- Virhepalaute laskeva-koko-aika (`N * dF / dtk / 1000`): Käytä vain kysytyn aikavälin pituutta, älä koko kuvaajan aikaa.
- Kuvan vaihtoteksti: Kuvaaja: magneettivuo ajan funktiona. Vuo kasvaa tasaisesti nollasta arvoon 12 mWb aikavälillä 0–400 ms, pysyy 12 mWb:ssä aikavälillä 400–600 ms ja pienenee tasaisesti nollaan aikavälillä 600–800 ms.

**English** (Induced voltage from a flux graph)

- Tilanne (kela): The graph shows the magnetic flux through one turn. The coil has ${{N}}$ turns.
- Kysymys: How large is the voltage induced in the coil between $600$ and $800\,\text{ms}$? Answer in $\text{V}$.
- Ratkaisu 1: **Given and asked.** Given: $N={{N}}$, the graph $\Phi(t)$. Asked: the magnitude of the induced voltage $e$.
- Ratkaisu 2: **Principle.** By the law of induction the voltage is the number of turns times the change of flux divided by the time. The change of flux and the time are read from the graph.
- Ratkaisu 3: **Formula.** $e=N\dfrac{|\Delta\Phi|}{\Delta t}$
- Ratkaisu 4: **Conversions.** From the graph: $|\Delta\Phi|=12\,\text{mWb}=0.012\,\text{Wb}$ and $\Delta t=0.20\,\text{s}$.
- Ratkaisu 5: **Substitution.** $e={{N}}\cdot\dfrac{0.012\,\text{Wb}}{0.20\,\text{s}}$
- Ratkaisu 6: **Answer.** $e={{a}}\,\text{V}$. The values read from the graph have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The steeper the graph, the larger the voltage. On the horizontal part the voltage is zero.
- Virhepalaute laskeva-N-puuttuu (`dF / dt / 1000`): There are many turns: multiply the voltage of one turn by the number of turns.
- Virhepalaute laskeva-koko-aika (`N * dF / dtk / 1000`): Use only the length of the asked time interval, not the time of the whole graph.
- Kuvan vaihtoteksti: Graph of magnetic flux against time. The flux rises uniformly from zero to 12 mWb between 0 and 400 ms, stays at 12 mWb between 400 and 600 ms and falls uniformly to zero between 600 and 800 ms.

**Selkosuomi** (Induktiojännite vuon kuvaajasta)

- Tilanne (kela): Kuvaaja näyttää magneettivuon yhden kierroksen läpi. Käämissä on ${{N}}$ kierrosta.
- Kysymys: Kuinka suuri induktiojännite käämiin indusoituu aikavälillä $600$–$800\,\text{ms}$? Vastaa yksikössä $\text{V}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $N={{N}}$, kuvaaja $\Phi(t)$. Kysytty: induktiojännitteen suuruus $e$.
- Ratkaisu 2: **Periaate.** Induktiolaki: jännite on kierrosten määrä kertaa vuon muutos jaettuna ajalla. Lue kuvaajasta vuon muutos ja aika.
- Ratkaisu 3: **Kaava.** $e=N\dfrac{|\Delta\Phi|}{\Delta t}$
- Ratkaisu 4: **Muunnokset.** Kuvaajasta: $|\Delta\Phi|=12\,\text{mWb}=0{,}012\,\text{Wb}$ ja $\Delta t=0{,}20\,\text{s}$.
- Ratkaisu 5: **Laskeminen.** $e={{N}}\cdot\dfrac{0{,}012\,\text{Wb}}{0{,}20\,\text{s}}$
- Ratkaisu 6: **Vastaus.** $e={{a}}\,\text{V}$. Kuvaajasta luetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Jyrkkä kuvaaja tarkoittaa suurta jännitettä. Vaakasuoralla osalla jännite on nolla.
- Virhepalaute laskeva-N-puuttuu (`dF / dt / 1000`): Kierroksia on monta: kerro yhden kierroksen jännite kierrosten lukumäärällä.
- Virhepalaute laskeva-koko-aika (`N * dF / dtk / 1000`): Käytä vain kysytyn välin aikaa, älä koko kuvaajan aikaa.
- Kuvan vaihtoteksti: Kuvaaja näyttää magneettivuon ajan funktiona. Välillä 0–400 ms vuo kasvaa nollasta arvoon 12 mWb. Välillä 400–600 ms vuo on 12 mWb. Välillä 600–800 ms vuo pienenee nollaan.

### tasainen

![tasainen](../../../assets/pics/fy7/fy7-rutiini-vuo.png)

**Esimerkki:** Kuvaaja näyttää yhden kierroksen läpi kulkevan magneettivuon. Käämissä on useita kierroksia. Kuinka suuri induktiojännite käämiin indusoituu aikavälillä $400$–$600\,\text{ms}$?

**Oikea vastaus:** $0\,\text{V}$, koska vuo ei muutu.

**Suomi** (Induktiojännite vuon kuvaajasta)

- Tilanne (kela): Kuvaaja näyttää yhden kierroksen läpi kulkevan magneettivuon. Käämissä on useita kierroksia.
- Kysymys: Kuinka suuri induktiojännite käämiin indusoituu aikavälillä $400$–$600\,\text{ms}$?
- Vaihtoehto nolla: $0\,\text{V}$, koska vuo ei muutu.
- Vaihtoehto suuri: Suurimmillaan, koska vuo on suurimmillaan.
- Vaihtoehto sama: Sama kuin aikavälillä $0$–$400\,\text{ms}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: kuvaaja $\Phi(t)$. Kysytty: jännite välillä $400$–$600\,\text{ms}$.
- Ratkaisu 2: **Periaate.** Induktiojännite syntyy vain, kun magneettivuo muuttuu.
- Ratkaisu 3: **Kaava.** $e=N\dfrac{|\Delta\Phi|}{\Delta t}$
- Ratkaisu 4: **Muunnokset.** Ei tarvita.
- Ratkaisu 5: **Sijoitus.** Vuo pysyy arvossa $12\,\text{mWb}$, joten $\Delta\Phi=0$.
- Ratkaisu 6: **Vastaus.** $e=0\,\text{V}$.
- Ratkaisu 7: **Järkevyys.** Jännite riippuu vuon muutosnopeudesta, ei vuon suuruudesta.
- Kuvan vaihtoteksti: Kuvaaja: magneettivuo ajan funktiona. Vuo kasvaa tasaisesti nollasta arvoon 12 mWb aikavälillä 0–400 ms, pysyy 12 mWb:ssä aikavälillä 400–600 ms ja pienenee tasaisesti nollaan aikavälillä 600–800 ms.

**English** (Induced voltage from a flux graph)

- Tilanne (kela): The graph shows the magnetic flux through one turn. The coil has many turns.
- Kysymys: How large is the voltage induced in the coil between $400$ and $600\,\text{ms}$?
- Vaihtoehto nolla: $0\,\text{V}$, because the flux does not change.
- Vaihtoehto suuri: At its greatest, because the flux is at its greatest.
- Vaihtoehto sama: The same as between $0$ and $400\,\text{ms}$.
- Ratkaisu 1: **Given and asked.** Given: the graph $\Phi(t)$. Asked: the voltage between $400$ and $600\,\text{ms}$.
- Ratkaisu 2: **Principle.** A voltage is induced only when the magnetic flux changes.
- Ratkaisu 3: **Formula.** $e=N\dfrac{|\Delta\Phi|}{\Delta t}$
- Ratkaisu 4: **Conversions.** Not needed.
- Ratkaisu 5: **Substitution.** The flux stays at $12\,\text{mWb}$, so $\Delta\Phi=0$.
- Ratkaisu 6: **Answer.** $e=0\,\text{V}$.
- Ratkaisu 7: **Reasonableness.** The voltage depends on the rate of change of the flux, not on its size.
- Kuvan vaihtoteksti: Graph of magnetic flux against time. The flux rises uniformly from zero to 12 mWb between 0 and 400 ms, stays at 12 mWb between 400 and 600 ms and falls uniformly to zero between 600 and 800 ms.

**Selkosuomi** (Induktiojännite vuon kuvaajasta)

- Tilanne (kela): Kuvaaja näyttää magneettivuon yhden kierroksen läpi. Käämissä on monta kierrosta.
- Kysymys: Kuinka suuri induktiojännite käämiin indusoituu aikavälillä $400$–$600\,\text{ms}$?
- Vaihtoehto nolla: $0\,\text{V}$, koska vuo ei muutu.
- Vaihtoehto suuri: Suurin, koska vuo on suurin.
- Vaihtoehto sama: Sama kuin aikavälillä $0$–$400\,\text{ms}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: kuvaaja $\Phi(t)$. Kysytty: jännite välillä $400$–$600\,\text{ms}$.
- Ratkaisu 2: **Periaate.** Induktiojännite syntyy vain, kun magneettivuo muuttuu.
- Ratkaisu 3: **Kaava.** $e=N\dfrac{|\Delta\Phi|}{\Delta t}$
- Ratkaisu 4: **Muunnokset.** Ei tarvita.
- Ratkaisu 5: **Laskeminen.** Vuo pysyy arvossa $12\,\text{mWb}$, joten $\Delta\Phi=0$.
- Ratkaisu 6: **Vastaus.** $e=0\,\text{V}$.
- Ratkaisu 7: **Onko järkevä?** Jännite riippuu siitä, kuinka nopeasti vuo muuttuu, ei vuon suuruudesta.
- Kuvan vaihtoteksti: Kuvaaja näyttää magneettivuon ajan funktiona. Välillä 0–400 ms vuo kasvaa nollasta arvoon 12 mWb. Välillä 400–600 ms vuo on 12 mWb. Välillä 600–800 ms vuo pienenee nollaan.

## 7. Liikkuvan johtimen jännite (fy7-5, `fy7-r-sauva`)

### jannite

![jannite](../../../assets/pics/fy7/fy7-5-rod.webp)

**Esimerkki:** $46{,}4\,\text{cm}$ pitkä sauva liikkuu kiskoilla nopeudella $5{,}51\,\text{m/s}$ kohtisuorassa $0{,}223\,\text{T}$:n magneettikenttää vastaan. Kuinka suuri jännite sauvan päiden välille indusoituu?

**Vastaus:** 0,570 (yksikkö: V)

**Suomi** (Liikkuvan johtimen jännite)

- Tilanne (kisko): ${{l}}\,\text{cm}$ pitkä sauva liikkuu kiskoilla nopeudella ${{v}}\,\text{m/s}$ kohtisuorassa ${{B}}\,\text{T}$:n magneettikenttää vastaan.
- Kysymys: Kuinka suuri jännite sauvan päiden välille indusoituu?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $l={{l}}\,\text{cm}$, $v={{v}}\,\text{m/s}$, $B={{B}}\,\text{T}$. Kysytty: induktiojännite $e$.
- Ratkaisu 2: **Periaate.** Kentässä liikkuvan sauvan päiden välille syntyy induktiojännite, koska magneettinen voima siirtää sauvan varauksia.
- Ratkaisu 3: **Kaava.** $e=vBl$
- Ratkaisu 4: **Muunnokset.** Pituus on senttimetreinä: $1\,\text{cm}=0{,}01\,\text{m}$.
- Ratkaisu 5: **Sijoitus.** $e={{v}}\,\text{m/s}\cdot{{B}}\,\text{T}\cdot{{l}}\cdot0{,}01\,\text{m}$
- Ratkaisu 6: **Vastaus.** $e={{a}}\,\text{V}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Jännite on pieni, mutta se kasvaa suoraan verrannollisesti nopeuteen.
- Virhepalaute jannite-cm (`B * l * v`): Muunna sauvan pituus metreiksi ennen sijoitusta.
- Kuvan vaihtoteksti: Johdinsauva liikkuu oikealle kahden kiskon päällä magneettikentässä, joka osoittaa kuvaan sisään. Kiskojen väliin on kytketty mittari, ja oikealla oleva jana merkitsee kiskojen väliä.

**English** (Voltage of a moving conductor)

- Tilanne (kisko): A rod ${{l}}\,\text{cm}$ long moves on rails at ${{v}}\,\text{m/s}$ perpendicular to a magnetic field of ${{B}}\,\text{T}$.
- Kysymys: How large is the voltage induced between the ends of the rod?
- Ratkaisu 1: **Given and asked.** Given: $l={{l}}\,\text{cm}$, $v={{v}}\,\text{m/s}$, $B={{B}}\,\text{T}$. Asked: the induced voltage $e$.
- Ratkaisu 2: **Principle.** A voltage is induced between the ends of a rod moving in a field, because the magnetic force moves the charges in the rod.
- Ratkaisu 3: **Formula.** $e=vBl$
- Ratkaisu 4: **Conversions.** The length is in centimetres: $1\,\text{cm}=0.01\,\text{m}$.
- Ratkaisu 5: **Substitution.** $e={{v}}\,\text{m/s}\cdot{{B}}\,\text{T}\cdot{{l}}\cdot0.01\,\text{m}$
- Ratkaisu 6: **Answer.** $e={{a}}\,\text{V}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The voltage is small, but it grows in direct proportion to the speed.
- Virhepalaute jannite-cm (`B * l * v`): Convert the length of the rod to metres before substituting.
- Kuvan vaihtoteksti: A conducting rod moves to the right on two rails in a magnetic field pointing into the picture. A meter is connected between the rails, and the segment on the right marks their separation.

**Selkosuomi** (Liikkuvan johtimen jännite)

- Tilanne (kisko): ${{l}}\,\text{cm}$ pitkä sauva liikkuu kiskoilla nopeudella ${{v}}\,\text{m/s}$ kohtisuorassa ${{B}}\,\text{T}$:n magneettikenttää vastaan.
- Kysymys: Kuinka suuri jännite sauvan päiden välille indusoituu?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $l={{l}}\,\text{cm}$, $v={{v}}\,\text{m/s}$, $B={{B}}\,\text{T}$. Kysytty: induktiojännite $e$.
- Ratkaisu 2: **Periaate.** Kun sauva liikkuu kentässä, sen päiden välille syntyy jännite.
- Ratkaisu 3: **Kaava.** $e=vBl$
- Ratkaisu 4: **Muunnokset.** Pituus on senttimetreinä: $1\,\text{cm}=0{,}01\,\text{m}$.
- Ratkaisu 5: **Laskeminen.** $e={{v}}\,\text{m/s}\cdot{{B}}\,\text{T}\cdot{{l}}\cdot0{,}01\,\text{m}$
- Ratkaisu 6: **Vastaus.** $e={{a}}\,\text{V}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Jännite on pieni. Se kasvaa, kun nopeus kasvaa.
- Virhepalaute jannite-cm (`B * l * v`): Muunna sauvan pituus metreiksi ennen sijoitusta.
- Kuvan vaihtoteksti: Sauva liikkuu oikealle kahden kiskon päällä. Magneettikenttä osoittaa kuvaan sisään. Kiskojen välissä on mittari. Oikea viiva näyttää kiskojen välin.

### nopeus

![nopeus](../../../assets/pics/fy7/fy7-5-rod.webp)

**Esimerkki:** Kiskoilla liukuvan $35{,}2\,\text{cm}$ pitkän sauvan päiden välillä mitataan jännite $0{,}263\,\text{V}$. Magneettivuon tiheys on $0{,}281\,\text{T}$ ja kenttä on kohtisuorassa sauvaa ja sen liikettä vastaan. Millä nopeudella sauva liikkuu?

**Vastaus:** 2,66 (yksikkö: m/s)

**Suomi** (Liikkuvan johtimen jännite)

- Tilanne (kisko): Kiskoilla liukuvan ${{l}}\,\text{cm}$ pitkän sauvan päiden välillä mitataan jännite ${{e}}\,\text{V}$. Magneettivuon tiheys on ${{B}}\,\text{T}$ ja kenttä on kohtisuorassa sauvaa ja sen liikettä vastaan.
- Kysymys: Millä nopeudella sauva liikkuu?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $l={{l}}\,\text{cm}$, $e={{e}}\,\text{V}$, $B={{B}}\,\text{T}$. Kysytty: nopeus $v$.
- Ratkaisu 2: **Periaate.** Kentässä liikkuvan sauvan päiden välille syntyy induktiojännite, koska magneettinen voima siirtää sauvan varauksia.
- Ratkaisu 3: **Kaava.** $e=vBl\;\Rightarrow\; v=\dfrac{e}{Bl}$
- Ratkaisu 4: **Muunnokset.** Pituus on senttimetreinä: $1\,\text{cm}=0{,}01\,\text{m}$.
- Ratkaisu 5: **Sijoitus.** $v=\dfrac{ {{e}}\,\text{V}}{ {{B}}\,\text{T}\cdot{{l}}\cdot0{,}01\,\text{m}}$
- Ratkaisu 6: **Vastaus.** $v={{a}}\,\text{m/s}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Mitä suurempi jännite samassa kentässä ja samalla sauvalla, sitä suurempi nopeus.
- Virhepalaute nopeus-cm (`e / (B * l)`): Muunna sauvan pituus metreiksi ennen sijoitusta.
- Kuvan vaihtoteksti: Johdinsauva liikkuu oikealle kahden kiskon päällä magneettikentässä, joka osoittaa kuvaan sisään. Kiskojen väliin on kytketty mittari, ja oikealla oleva jana merkitsee kiskojen väliä.

**English** (Voltage of a moving conductor)

- Tilanne (kisko): The voltage ${{e}}\,\text{V}$ is measured between the ends of a rod ${{l}}\,\text{cm}$ long sliding on rails. The magnetic flux density is ${{B}}\,\text{T}$, and the field is perpendicular to the rod and its motion.
- Kysymys: At what speed does the rod move?
- Ratkaisu 1: **Given and asked.** Given: $l={{l}}\,\text{cm}$, $e={{e}}\,\text{V}$, $B={{B}}\,\text{T}$. Asked: the speed $v$.
- Ratkaisu 2: **Principle.** A voltage is induced between the ends of a rod moving in a field, because the magnetic force moves the charges in the rod.
- Ratkaisu 3: **Formula.** $e=vBl\;\Rightarrow\; v=\dfrac{e}{Bl}$
- Ratkaisu 4: **Conversions.** The length is in centimetres: $1\,\text{cm}=0.01\,\text{m}$.
- Ratkaisu 5: **Substitution.** $v=\dfrac{ {{e}}\,\text{V}}{ {{B}}\,\text{T}\cdot{{l}}\cdot0.01\,\text{m}}$
- Ratkaisu 6: **Answer.** $v={{a}}\,\text{m/s}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** In the same field and with the same rod, a larger voltage means a larger speed.
- Virhepalaute nopeus-cm (`e / (B * l)`): Convert the length of the rod to metres before substituting.
- Kuvan vaihtoteksti: A conducting rod moves to the right on two rails in a magnetic field pointing into the picture. A meter is connected between the rails, and the segment on the right marks their separation.

**Selkosuomi** (Liikkuvan johtimen jännite)

- Tilanne (kisko): Kiskoilla liukuvan ${{l}}\,\text{cm}$ pitkän sauvan päiden välillä mitataan jännite ${{e}}\,\text{V}$. Magneettivuon tiheys on ${{B}}\,\text{T}$ ja kenttä on kohtisuorassa sauvaa ja sen liikettä vastaan.
- Kysymys: Millä nopeudella sauva liikkuu?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $l={{l}}\,\text{cm}$, $e={{e}}\,\text{V}$, $B={{B}}\,\text{T}$. Kysytty: nopeus $v$.
- Ratkaisu 2: **Periaate.** Kun sauva liikkuu kentässä, sen päiden välille syntyy jännite.
- Ratkaisu 3: **Kaava.** $e=vBl\;\Rightarrow\; v=\dfrac{e}{Bl}$
- Ratkaisu 4: **Muunnokset.** Pituus on senttimetreinä: $1\,\text{cm}=0{,}01\,\text{m}$.
- Ratkaisu 5: **Laskeminen.** $v=\dfrac{ {{e}}\,\text{V}}{ {{B}}\,\text{T}\cdot{{l}}\cdot0{,}01\,\text{m}}$
- Ratkaisu 6: **Vastaus.** $v={{a}}\,\text{m/s}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Kun jännite on suurempi, myös nopeus on suurempi.
- Virhepalaute nopeus-cm (`e / (B * l)`): Muunna sauvan pituus metreiksi ennen sijoitusta.
- Kuvan vaihtoteksti: Sauva liikkuu oikealle kahden kiskon päällä. Magneettikenttä osoittaa kuvaan sisään. Kiskojen välissä on mittari. Oikea viiva näyttää kiskojen välin.

## 8. Generaattorin jännite (fy7-7, `fy7-r-generaattori`)

### huippu

![huippu](../../../assets/pics/fy7/fy7-7-generator.webp)

**Esimerkki:** Generaattorin käämissä on $374$ kierrosta, ja sen pinta-ala on $87{,}2\,\text{cm}^2$. Käämi pyörii taajuudella $47{,}9\,\text{Hz}$ tasaisessa magneettikentässä, joka on kohtisuorassa pyörimisakselia vastaan. Magneettivuon tiheys on $0{,}0648\,\text{T}$. Mikä on jännitteen huippuarvo?

**Vastaus:** 63,6 (yksikkö: V)

**Suomi** (Generaattorin jännite)

- Tilanne (voimala): Generaattorin käämissä on ${{N}}$ kierrosta, ja sen pinta-ala on ${{A}}\,\text{cm}^2$. Käämi pyörii taajuudella ${{f}}\,\text{Hz}$ tasaisessa magneettikentässä, joka on kohtisuorassa pyörimisakselia vastaan. Magneettivuon tiheys on ${{B}}\,\text{T}$.
- Kysymys: Mikä on jännitteen huippuarvo?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $N={{N}}$, $A={{A}}\,\text{cm}^2$, $f={{f}}\,\text{Hz}$, $B={{B}}\,\text{T}$. Kysytty: huippuarvo $e_0$.
- Ratkaisu 2: **Periaate.** Pyörivässä käämissä magneettivuo muuttuu jatkuvasti, joten käämiin syntyy sinimuotoinen vaihtojännite.
- Ratkaisu 3: **Kaava.** $e_0=NBA\cdot2\pi f$
- Ratkaisu 4: **Muunnokset.** $1\,\text{cm}^2=10^{-4}\,\text{m}^2$.
- Ratkaisu 5: **Sijoitus.** $e_0={{N}}\cdot{{B}}\,\text{T}\cdot{{A}}\cdot10^{-4}\,\text{m}^2\cdot2\pi\cdot{{f}}\,\text{Hz}$
- Ratkaisu 6: **Vastaus.** $e_0={{a}}\,\text{V}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Huippuarvo kasvaa, kun kierroksia, kenttää, pinta-alaa tai pyörimistaajuutta lisätään.
- Virhepalaute huippu-2pi (`N * B * A * f / 10000`): Huippuarvon kaavassa on kulmanopeus $2\pi f$, ei pelkkä taajuus.
- Virhepalaute huippu-cm2 (`N * B * A * 2 * 3.14159265358979 * f`): Muunna pinta-ala neliömetreiksi ennen sijoitusta.
- Kuvan vaihtoteksti: Generaattorin periaate: suorakulmainen silmukka pyörii magneetin napojen välissä. Liukurenkaat ja harjat johtavat virran lamppuun.

**English** (Voltage of a generator)

- Tilanne (voimala): The coil of a generator has ${{N}}$ turns and an area of ${{A}}\,\text{cm}^2$. The coil rotates at the frequency ${{f}}\,\text{Hz}$ in a uniform magnetic field perpendicular to the axis of rotation. The flux density is ${{B}}\,\text{T}$.
- Kysymys: What is the peak value of the voltage?
- Ratkaisu 1: **Given and asked.** Given: $N={{N}}$, $A={{A}}\,\text{cm}^2$, $f={{f}}\,\text{Hz}$, $B={{B}}\,\text{T}$. Asked: the peak value $e_0$.
- Ratkaisu 2: **Principle.** In a rotating coil the magnetic flux changes all the time, so a sinusoidal alternating voltage is induced.
- Ratkaisu 3: **Formula.** $e_0=NBA\cdot2\pi f$
- Ratkaisu 4: **Conversions.** $1\,\text{cm}^2=10^{-4}\,\text{m}^2$.
- Ratkaisu 5: **Substitution.** $e_0={{N}}\cdot{{B}}\,\text{T}\cdot{{A}}\cdot10^{-4}\,\text{m}^2\cdot2\pi\cdot{{f}}\,\text{Hz}$
- Ratkaisu 6: **Answer.** $e_0={{a}}\,\text{V}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The peak value grows with more turns, a stronger field, a larger area or a higher frequency.
- Virhepalaute huippu-2pi (`N * B * A * f / 10000`): The formula has the angular speed $2\pi f$, not just the frequency.
- Virhepalaute huippu-cm2 (`N * B * A * 2 * 3.14159265358979 * f`): Convert the area to square metres before substituting.
- Kuvan vaihtoteksti: The principle of a generator: a rectangular loop rotates between the poles of a magnet. Slip rings and brushes lead the current to a lamp.

**Selkosuomi** (Generaattorin jännite)

- Tilanne (voimala): Generaattorin käämissä on ${{N}}$ kierrosta. Käämin pinta-ala on ${{A}}\,\text{cm}^2$. Käämi pyörii taajuudella ${{f}}\,\text{Hz}$. Kenttä on tasainen ja kohtisuorassa pyörimisakselia vastaan. Magneettivuon tiheys on ${{B}}\,\text{T}$.
- Kysymys: Mikä on jännitteen huippuarvo?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $N={{N}}$, $A={{A}}\,\text{cm}^2$, $f={{f}}\,\text{Hz}$, $B={{B}}\,\text{T}$. Kysytty: huippuarvo $e_0$.
- Ratkaisu 2: **Periaate.** Käämi pyörii, joten magneettivuo muuttuu koko ajan. Syntyy vaihtojännite.
- Ratkaisu 3: **Kaava.** $e_0=NBA\cdot2\pi f$
- Ratkaisu 4: **Muunnokset.** $1\,\text{cm}^2=10^{-4}\,\text{m}^2$.
- Ratkaisu 5: **Laskeminen.** $e_0={{N}}\cdot{{B}}\,\text{T}\cdot{{A}}\cdot10^{-4}\,\text{m}^2\cdot2\pi\cdot{{f}}\,\text{Hz}$
- Ratkaisu 6: **Vastaus.** $e_0={{a}}\,\text{V}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Jännite kasvaa, kun kierroksia, kenttää, pinta-alaa tai nopeutta lisätään.
- Virhepalaute huippu-2pi (`N * B * A * f / 10000`): Kaavassa on $2\pi f$, ei pelkkä $f$.
- Virhepalaute huippu-cm2 (`N * B * A * 2 * 3.14159265358979 * f`): Muunna pinta-ala neliömetreiksi ennen sijoitusta.
- Kuvan vaihtoteksti: Generaattori: silmukka pyörii magneetin napojen välissä. Renkaat ja harjat vievät virran lamppuun.

### tehollinen

![tehollinen](../../../assets/pics/fy7/fy7-7-generator.webp)

**Esimerkki:** Generaattorin käämissä on $259$ kierrosta, ja sen pinta-ala on $66{,}2\,\text{cm}^2$. Käämi pyörii taajuudella $25{,}3\,\text{Hz}$ tasaisessa magneettikentässä, joka on kohtisuorassa pyörimisakselia vastaan. Magneettivuon tiheys on $0{,}252\,\text{T}$. Mikä on jännitteen tehollinen arvo?

**Vastaus:** 48,6 (yksikkö: V)

**Suomi** (Generaattorin jännite)

- Tilanne (voimala): Generaattorin käämissä on ${{N}}$ kierrosta, ja sen pinta-ala on ${{A}}\,\text{cm}^2$. Käämi pyörii taajuudella ${{f}}\,\text{Hz}$ tasaisessa magneettikentässä, joka on kohtisuorassa pyörimisakselia vastaan. Magneettivuon tiheys on ${{B}}\,\text{T}$.
- Kysymys: Mikä on jännitteen tehollinen arvo?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $N={{N}}$, $A={{A}}\,\text{cm}^2$, $f={{f}}\,\text{Hz}$, $B={{B}}\,\text{T}$. Kysytty: tehollinen arvo $U$.
- Ratkaisu 2: **Periaate.** Ensin lasketaan huippuarvo. Sinimuotoisen jännitteen tehollinen arvo on huippuarvo jaettuna luvulla $\sqrt{2}$.
- Ratkaisu 3: **Kaava.** $U=\dfrac{e_0}{\sqrt2}=\dfrac{NBA\cdot2\pi f}{\sqrt2}$
- Ratkaisu 4: **Muunnokset.** $1\,\text{cm}^2=10^{-4}\,\text{m}^2$.
- Ratkaisu 5: **Sijoitus.** $U=\dfrac{1}{\sqrt2}\cdot{{N}}\cdot{{B}}\,\text{T}\cdot{{A}}\cdot10^{-4}\,\text{m}^2\cdot2\pi\cdot{{f}}\,\text{Hz}$
- Ratkaisu 6: **Vastaus.** $U={{a}}\,\text{V}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Tehollinen arvo on noin $71\,\%$ huippuarvosta.
- Virhepalaute tehollinen-huippu (`N * B * A * 2 * 3.14159265358979 * f / 10000`): Tämä on huippuarvo. Jaa se vielä luvulla $\sqrt2$.
- Virhepalaute tehollinen-kertaa (`N * B * A * 2 * 3.14159265358979 * f * sqrt(2) / 10000`): Tehollinen arvo on huippuarvoa pienempi: jaa, älä kerro.
- Kuvan vaihtoteksti: Generaattorin periaate: suorakulmainen silmukka pyörii magneetin napojen välissä. Liukurenkaat ja harjat johtavat virran lamppuun.

**English** (Voltage of a generator)

- Tilanne (voimala): The coil of a generator has ${{N}}$ turns and an area of ${{A}}\,\text{cm}^2$. The coil rotates at the frequency ${{f}}\,\text{Hz}$ in a uniform magnetic field perpendicular to the axis of rotation. The flux density is ${{B}}\,\text{T}$.
- Kysymys: What is the effective (rms) value of the voltage?
- Ratkaisu 1: **Given and asked.** Given: $N={{N}}$, $A={{A}}\,\text{cm}^2$, $f={{f}}\,\text{Hz}$, $B={{B}}\,\text{T}$. Asked: the effective value $U$.
- Ratkaisu 2: **Principle.** First calculate the peak value. The effective value of a sinusoidal voltage is the peak value divided by $\sqrt{2}$.
- Ratkaisu 3: **Formula.** $U=\dfrac{e_0}{\sqrt2}=\dfrac{NBA\cdot2\pi f}{\sqrt2}$
- Ratkaisu 4: **Conversions.** $1\,\text{cm}^2=10^{-4}\,\text{m}^2$.
- Ratkaisu 5: **Substitution.** $U=\dfrac{1}{\sqrt2}\cdot{{N}}\cdot{{B}}\,\text{T}\cdot{{A}}\cdot10^{-4}\,\text{m}^2\cdot2\pi\cdot{{f}}\,\text{Hz}$
- Ratkaisu 6: **Answer.** $U={{a}}\,\text{V}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The effective value is about $71\,\%$ of the peak value.
- Virhepalaute tehollinen-huippu (`N * B * A * 2 * 3.14159265358979 * f / 10000`): This is the peak value. Divide it by $\sqrt2$.
- Virhepalaute tehollinen-kertaa (`N * B * A * 2 * 3.14159265358979 * f * sqrt(2) / 10000`): The effective value is smaller than the peak value: divide, do not multiply.
- Kuvan vaihtoteksti: The principle of a generator: a rectangular loop rotates between the poles of a magnet. Slip rings and brushes lead the current to a lamp.

**Selkosuomi** (Generaattorin jännite)

- Tilanne (voimala): Generaattorin käämissä on ${{N}}$ kierrosta. Käämin pinta-ala on ${{A}}\,\text{cm}^2$. Käämi pyörii taajuudella ${{f}}\,\text{Hz}$. Kenttä on tasainen ja kohtisuorassa pyörimisakselia vastaan. Magneettivuon tiheys on ${{B}}\,\text{T}$.
- Kysymys: Mikä on jännitteen tehollinen arvo?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $N={{N}}$, $A={{A}}\,\text{cm}^2$, $f={{f}}\,\text{Hz}$, $B={{B}}\,\text{T}$. Kysytty: tehollinen arvo $U$.
- Ratkaisu 2: **Periaate.** Laske ensin huippuarvo. Tehollinen arvo on huippuarvo jaettuna luvulla $\sqrt{2}$.
- Ratkaisu 3: **Kaava.** $U=\dfrac{e_0}{\sqrt2}=\dfrac{NBA\cdot2\pi f}{\sqrt2}$
- Ratkaisu 4: **Muunnokset.** $1\,\text{cm}^2=10^{-4}\,\text{m}^2$.
- Ratkaisu 5: **Laskeminen.** $U=\dfrac{1}{\sqrt2}\cdot{{N}}\cdot{{B}}\,\text{T}\cdot{{A}}\cdot10^{-4}\,\text{m}^2\cdot2\pi\cdot{{f}}\,\text{Hz}$
- Ratkaisu 6: **Vastaus.** $U={{a}}\,\text{V}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Tehollinen arvo on noin $71\,\%$ huippuarvosta.
- Virhepalaute tehollinen-huippu (`N * B * A * 2 * 3.14159265358979 * f / 10000`): Tämä on huippuarvo. Jaa se vielä luvulla $\sqrt2$.
- Virhepalaute tehollinen-kertaa (`N * B * A * 2 * 3.14159265358979 * f * sqrt(2) / 10000`): Tehollinen arvo on huippuarvoa pienempi: jaa, älä kerro.
- Kuvan vaihtoteksti: Generaattori: silmukka pyörii magneetin napojen välissä. Renkaat ja harjat vievät virran lamppuun.

## 9. Siirtojohdon tehohäviö (fy7-8, `fy7-r-siirtohavio`)

### virta

![virta](../../../assets/pics/fy7/fy7-8-grid.webp)

**Esimerkki:** Voimalaitos lähettää siirtojohtoon tehon $9{,}65\,\text{MW}$ jännitteellä $313\,\text{kV}$. Kuinka suuri virta johdossa kulkee?

**Vastaus:** 30,8 (yksikkö: A)

**Suomi** (Siirtojohdon tehohäviö)

- Tilanne (linja): Voimalaitos lähettää siirtojohtoon tehon ${{P}}\,\text{MW}$ jännitteellä ${{U}}\,\text{kV}$.
- Kysymys: Kuinka suuri virta johdossa kulkee?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $P={{P}}\,\text{MW}$, $U={{U}}\,\text{kV}$. Kysytty: virta $I$.
- Ratkaisu 2: **Periaate.** Sähköteho on jännitteen ja virran tulo.
- Ratkaisu 3: **Kaava.** $P=UI\;\Rightarrow\; I=\dfrac{P}{U}$
- Ratkaisu 4: **Muunnokset.** $1\,\text{MW}=10^{6}\,\text{W}$ ja $1\,\text{kV}=1000\,\text{V}$.
- Ratkaisu 5: **Sijoitus.** $I=\dfrac{ {{P}}\cdot10^{6}\,\text{W}}{ {{U}}\cdot1000\,\text{V}}$
- Ratkaisu 6: **Vastaus.** $I={{a}}\,\text{A}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Suuri jännite pitää virran pienenä, vaikka teho on suuri.
- Virhepalaute virta-etuliite (`P / U`): Tarkista etuliitteet: mega on miljoona ja kilo tuhat.
- Kuvan vaihtoteksti: Sähkönsiirto: voimalaitokselta muuntajan kautta suurjännitelinjaa pitkin muuntoasemille ja kotiin.

**English** (Power loss in a transmission line)

- Tilanne (linja): A power station sends the power ${{P}}\,\text{MW}$ into a transmission line at the voltage ${{U}}\,\text{kV}$.
- Kysymys: How large is the current in the line?
- Ratkaisu 1: **Given and asked.** Given: $P={{P}}\,\text{MW}$, $U={{U}}\,\text{kV}$. Asked: the current $I$.
- Ratkaisu 2: **Principle.** Electric power is the product of voltage and current.
- Ratkaisu 3: **Formula.** $P=UI\;\Rightarrow\; I=\dfrac{P}{U}$
- Ratkaisu 4: **Conversions.** $1\,\text{MW}=10^{6}\,\text{W}$ and $1\,\text{kV}=1000\,\text{V}$.
- Ratkaisu 5: **Substitution.** $I=\dfrac{ {{P}}\cdot10^{6}\,\text{W}}{ {{U}}\cdot1000\,\text{V}}$
- Ratkaisu 6: **Answer.** $I={{a}}\,\text{A}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The high voltage keeps the current small although the power is large.
- Virhepalaute virta-etuliite (`P / U`): Check the prefixes: mega is a million and kilo a thousand.
- Kuvan vaihtoteksti: Electricity transmission: from the power station through a transformer along a high-voltage line to substations and to a home.

**Selkosuomi** (Siirtojohdon tehohäviö)

- Tilanne (linja): Voimalaitos lähettää siirtojohtoon tehon ${{P}}\,\text{MW}$ jännitteellä ${{U}}\,\text{kV}$.
- Kysymys: Kuinka suuri virta johdossa kulkee?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $P={{P}}\,\text{MW}$, $U={{U}}\,\text{kV}$. Kysytty: virta $I$.
- Ratkaisu 2: **Periaate.** Sähköteho on jännitteen ja virran tulo.
- Ratkaisu 3: **Kaava.** $P=UI\;\Rightarrow\; I=\dfrac{P}{U}$
- Ratkaisu 4: **Muunnokset.** $1\,\text{MW}=10^{6}\,\text{W}$ ja $1\,\text{kV}=1000\,\text{V}$.
- Ratkaisu 5: **Laskeminen.** $I=\dfrac{ {{P}}\cdot10^{6}\,\text{W}}{ {{U}}\cdot1000\,\text{V}}$
- Ratkaisu 6: **Vastaus.** $I={{a}}\,\text{A}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Suuri jännite pitää virran pienenä, vaikka teho on suuri.
- Virhepalaute virta-etuliite (`P / U`): Tarkista etuliitteet: mega on miljoona ja kilo tuhat.
- Kuvan vaihtoteksti: Sähkö kulkee voimalasta muuntajan ja korkeajännitelinjan kautta kotiin.

### havio

![havio](../../../assets/pics/fy7/fy7-8-grid.webp)

**Esimerkki:** Voimalaitos lähettää tehon $5{,}23\,\text{MW}$ jännitteellä $256\,\text{kV}$. Johtimien yhteisresistanssi (meno ja paluu) on $23{,}5\,\Omega$. Kuinka suuri on johdon tehohäviö? Vastaa yksikössä $\text{kW}$.

**Vastaus:** 9,81 (yksikkö: kW)

**Suomi** (Siirtojohdon tehohäviö)

- Tilanne (linja): Voimalaitos lähettää tehon ${{P}}\,\text{MW}$ jännitteellä ${{U}}\,\text{kV}$. Johtimien yhteisresistanssi (meno ja paluu) on ${{R}}\,\Omega$.
- Kysymys: Kuinka suuri on johdon tehohäviö? Vastaa yksikössä $\text{kW}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $P={{P}}\,\text{MW}$, $U={{U}}\,\text{kV}$, $R={{R}}\,\Omega$. Kysytty: tehohäviö $P_\text{h}$.
- Ratkaisu 2: **Periaate.** Johdossa sähköenergiaa muuttuu sisäenergiaksi, joka siirtyy lämpönä ympäristöön. Häviöteho riippuu virran neliöstä.
- Ratkaisu 3: **Kaava.** $I=\dfrac{P}{U}$ ja $P_\text{h}=RI^2=R\left(\dfrac{P}{U}\right)^2$
- Ratkaisu 4: **Muunnokset.** $1\,\text{MW}=10^{6}\,\text{W}$ ja $1\,\text{kV}=1000\,\text{V}$. Tulos muunnetaan kilowateiksi.
- Ratkaisu 5: **Sijoitus.** $P_\text{h}={{R}}\,\Omega\cdot\left(\dfrac{ {{P}}\cdot10^{6}\,\text{W}}{ {{U}}\cdot1000\,\text{V}}\right)^2$
- Ratkaisu 6: **Vastaus.** $P_\text{h}={{a}}\,\text{kW}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Häviö on vain pieni osa siirretystä tehosta.
- Virhepalaute havio-UR (`U^2 / R * 1000`): Siirtojännite ei ole johdossa oleva jännitehäviö. Laske ensin virta ja sitten $RI^2$.
- Virhepalaute havio-nelio (`R * P / U`): Häviötehossa virta on korotettava toiseen potenssiin.
- Kuvan vaihtoteksti: Sähkönsiirto: voimalaitokselta muuntajan kautta suurjännitelinjaa pitkin muuntoasemille ja kotiin.

**English** (Power loss in a transmission line)

- Tilanne (linja): A power station sends the power ${{P}}\,\text{MW}$ at the voltage ${{U}}\,\text{kV}$. The total resistance of the conductors (there and back) is ${{R}}\,\Omega$.
- Kysymys: How large is the power loss in the line? Answer in $\text{kW}$.
- Ratkaisu 1: **Given and asked.** Given: $P={{P}}\,\text{MW}$, $U={{U}}\,\text{kV}$, $R={{R}}\,\Omega$. Asked: the power loss $P_\text{h}$.
- Ratkaisu 2: **Principle.** In the line electrical energy changes into internal energy, which is transferred to the surroundings as heat. The lost power depends on the square of the current.
- Ratkaisu 3: **Formula.** $I=\dfrac{P}{U}$ and $P_\text{h}=RI^2=R\left(\dfrac{P}{U}\right)^2$
- Ratkaisu 4: **Conversions.** $1\,\text{MW}=10^{6}\,\text{W}$ and $1\,\text{kV}=1000\,\text{V}$. The result is converted to kilowatts.
- Ratkaisu 5: **Substitution.** $P_\text{h}={{R}}\,\Omega\cdot\left(\dfrac{ {{P}}\cdot10^{6}\,\text{W}}{ {{U}}\cdot1000\,\text{V}}\right)^2$
- Ratkaisu 6: **Answer.** $P_\text{h}={{a}}\,\text{kW}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The loss is only a small part of the transmitted power.
- Virhepalaute havio-UR (`U^2 / R * 1000`): The transmission voltage is not the voltage drop along the line. Calculate the current first and then $RI^2$.
- Virhepalaute havio-nelio (`R * P / U`): The current must be squared in the power loss.
- Kuvan vaihtoteksti: Electricity transmission: from the power station through a transformer along a high-voltage line to substations and to a home.

**Selkosuomi** (Siirtojohdon tehohäviö)

- Tilanne (linja): Voimalaitos lähettää tehon ${{P}}\,\text{MW}$ jännitteellä ${{U}}\,\text{kV}$. Molempien johtimien resistanssi yhteensä on ${{R}}\,\Omega$.
- Kysymys: Kuinka suuri on johdon tehohäviö? Vastaa yksikössä $\text{kW}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $P={{P}}\,\text{MW}$, $U={{U}}\,\text{kV}$, $R={{R}}\,\Omega$. Kysytty: tehohäviö $P_\text{h}$.
- Ratkaisu 2: **Periaate.** Johdossa sähköenergiaa muuttuu sisäenergiaksi. Se siirtyy lämpönä ympäristöön. Häviö riippuu virran neliöstä.
- Ratkaisu 3: **Kaava.** $I=\dfrac{P}{U}$ ja $P_\text{h}=RI^2=R\left(\dfrac{P}{U}\right)^2$
- Ratkaisu 4: **Muunnokset.** $1\,\text{MW}=10^{6}\,\text{W}$ ja $1\,\text{kV}=1000\,\text{V}$. Tulos muunnetaan kilowateiksi.
- Ratkaisu 5: **Laskeminen.** $P_\text{h}={{R}}\,\Omega\cdot\left(\dfrac{ {{P}}\cdot10^{6}\,\text{W}}{ {{U}}\cdot1000\,\text{V}}\right)^2$
- Ratkaisu 6: **Vastaus.** $P_\text{h}={{a}}\,\text{kW}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Häviö on vain pieni osa siirretystä tehosta.
- Virhepalaute havio-UR (`U^2 / R * 1000`): Siirtojännite ei ole johdon jännitehäviö. Laske ensin virta, sitten $RI^2$.
- Virhepalaute havio-nelio (`R * P / U`): Häviötehossa virta on korotettava toiseen potenssiin.
- Kuvan vaihtoteksti: Sähkö kulkee voimalasta muuntajan ja korkeajännitelinjan kautta kotiin.

### kaksinkertainen

![kaksinkertainen](../../../assets/pics/fy7/fy7-8-grid.webp)

**Esimerkki:** Sama teho siirretään samaa johtoa pitkin kaksinkertaisella jännitteellä. Miten johdon tehohäviö muuttuu?

**Oikea vastaus:** Se pienenee neljäsosaan.

**Suomi** (Siirtojohdon tehohäviö)

- Tilanne (linja): Sama teho siirretään samaa johtoa pitkin kaksinkertaisella jännitteellä.
- Kysymys: Miten johdon tehohäviö muuttuu?
- Vaihtoehto neljasosa: Se pienenee neljäsosaan.
- Vaihtoehto puolet: Se pienenee puoleen.
- Vaihtoehto nelja: Se nelinkertaistuu.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: sama teho ja johto, jännite kaksinkertainen. Kysytty: häviötehon muutos.
- Ratkaisu 2: **Periaate.** Häviöteho on $P_\text{h}=RI^2$, ja virta on $I=P/U$.
- Ratkaisu 3: **Kaava.** $P_\text{h}=R\left(\dfrac{P}{U}\right)^2$
- Ratkaisu 4: **Muunnokset.** Ei tarvita.
- Ratkaisu 5: **Sijoitus.** Kun $U$ on kaksinkertainen, $I$ on puolet ja $I^2$ neljäsosa.
- Ratkaisu 6: **Vastaus.** Häviöteho pienenee neljäsosaan.
- Ratkaisu 7: **Järkevyys.** Siksi sähkö siirretään pitkät matkat suurella jännitteellä.
- Kuvan vaihtoteksti: Sähkönsiirto: voimalaitokselta muuntajan kautta suurjännitelinjaa pitkin muuntoasemille ja kotiin.

**English** (Power loss in a transmission line)

- Tilanne (linja): The same power is transmitted along the same line at twice the voltage.
- Kysymys: How does the power loss in the line change?
- Vaihtoehto neljasosa: It drops to a quarter.
- Vaihtoehto puolet: It is halved.
- Vaihtoehto nelja: It becomes four times as large.
- Ratkaisu 1: **Given and asked.** Given: the same power and line, twice the voltage. Asked: the change in the lost power.
- Ratkaisu 2: **Principle.** The lost power is $P_\text{h}=RI^2$, and the current is $I=P/U$.
- Ratkaisu 3: **Formula.** $P_\text{h}=R\left(\dfrac{P}{U}\right)^2$
- Ratkaisu 4: **Conversions.** Not needed.
- Ratkaisu 5: **Substitution.** When $U$ is doubled, $I$ is halved and $I^2$ is a quarter.
- Ratkaisu 6: **Answer.** The lost power drops to a quarter.
- Ratkaisu 7: **Reasonableness.** This is why electricity is sent over long distances at high voltage.
- Kuvan vaihtoteksti: Electricity transmission: from the power station through a transformer along a high-voltage line to substations and to a home.

**Selkosuomi** (Siirtojohdon tehohäviö)

- Tilanne (linja): Sama teho siirretään samassa johdossa. Jännite on kaksi kertaa suurempi.
- Kysymys: Miten johdon tehohäviö muuttuu?
- Vaihtoehto neljasosa: Se pienenee neljäsosaan.
- Vaihtoehto puolet: Se pienenee puoleen.
- Vaihtoehto nelja: Se nelinkertaistuu.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: sama teho ja johto, jännite kaksinkertainen. Kysytty: häviötehon muutos.
- Ratkaisu 2: **Periaate.** Häviöteho on $P_\text{h}=RI^2$, ja virta on $I=P/U$.
- Ratkaisu 3: **Kaava.** $P_\text{h}=R\left(\dfrac{P}{U}\right)^2$
- Ratkaisu 4: **Muunnokset.** Ei tarvita.
- Ratkaisu 5: **Laskeminen.** Kun $U$ on kaksinkertainen, $I$ on puolet ja $I^2$ neljäsosa.
- Ratkaisu 6: **Vastaus.** Häviöteho pienenee neljäsosaan.
- Ratkaisu 7: **Onko järkevä?** Siksi sähkö siirretään pitkät matkat suurella jännitteellä.
- Kuvan vaihtoteksti: Sähkö kulkee voimalasta muuntajan ja korkeajännitelinjan kautta kotiin.

## 10. Wienin siirtymälaki (fy7-9, `fy7-r-wien`)

### aallonpituus

**Esimerkki:** Tähden pintalämpötila on $5772\,\text{K}$. Millä aallonpituudella tähden spektrin huippu on? Vastaa yksikössä $\text{nm}$.

**Vastaus:** 502,1 (yksikkö: nm)

**Suomi** (Wienin siirtymälaki)

- Tilanne (tahti): Tähden pintalämpötila on ${{T}}\,\text{K}$.
- Kysymys: Millä aallonpituudella tähden spektrin huippu on? Vastaa yksikössä $\text{nm}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $T={{T}}\,\text{K}$, $b=2{,}898\cdot10^{-3}\,\text{m}\cdot\text{K}$. Kysytty: spektrin huipun aallonpituus $\lambda_\text{max}$.
- Ratkaisu 2: **Periaate.** Mustan kappaleen spektrin huipun aallonpituus riippuu vain pintalämpötilasta (Wienin siirtymälaki). Kappale oletetaan mustaksi kappaleeksi.
- Ratkaisu 3: **Kaava.** $\lambda_\text{max}T=b\;\Rightarrow\;\lambda_\text{max}=\dfrac{b}{T}$
- Ratkaisu 4: **Muunnokset.** Lämpötila on valmiiksi kelvineinä. Tulos muunnetaan nanometreiksi.
- Ratkaisu 5: **Sijoitus.** $\lambda_\text{max}=\dfrac{2{,}898\cdot10^{-3}\,\text{m}\cdot\text{K}}{ {{T}}\,\text{K}}$
- Ratkaisu 6: **Vastaus.** $\lambda_\text{max}={{a}}\,\text{nm}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Mitä kuumempi tähti, sitä lyhyempi on huipun aallonpituus.
- Virhepalaute aallonpituus-kertaluku (`b / T * 1000000`): Tarkista kymmenpotenssit: lämpötila on tuhansia kelvinejä, ja $1\,\text{nm}=10^{-9}\,\text{m}$.

**English** (Wien's displacement law)

- Tilanne (tahti): The surface temperature of a star is ${{T}}\,\text{K}$.
- Kysymys: At what wavelength is the peak of the star's spectrum? Answer in $\text{nm}$.
- Ratkaisu 1: **Given and asked.** Given: $T={{T}}\,\text{K}$, $b=2.898\cdot10^{-3}\,\text{m}\cdot\text{K}$. Asked: the peak wavelength $\lambda_\text{max}$.
- Ratkaisu 2: **Principle.** The wavelength of the peak of a black-body spectrum depends only on the surface temperature (Wien's displacement law). The object is assumed to be a black body.
- Ratkaisu 3: **Formula.** $\lambda_\text{max}T=b\;\Rightarrow\;\lambda_\text{max}=\dfrac{b}{T}$
- Ratkaisu 4: **Conversions.** The temperature is already in kelvins. The result is converted to nanometres.
- Ratkaisu 5: **Substitution.** $\lambda_\text{max}=\dfrac{2.898\cdot10^{-3}\,\text{m}\cdot\text{K}}{ {{T}}\,\text{K}}$
- Ratkaisu 6: **Answer.** $\lambda_\text{max}={{a}}\,\text{nm}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The hotter the star, the shorter the peak wavelength.
- Virhepalaute aallonpituus-kertaluku (`b / T * 1000000`): Check the powers of ten: the temperature is thousands of kelvins, and $1\,\text{nm}=10^{-9}\,\text{m}$.

**Selkosuomi** (Wienin siirtymälaki)

- Tilanne (tahti): Tähden pintalämpötila on ${{T}}\,\text{K}$.
- Kysymys: Millä aallonpituudella tähden spektrin huippu on? Vastaa yksikössä $\text{nm}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $T={{T}}\,\text{K}$, $b=2{,}898\cdot10^{-3}\,\text{m}\cdot\text{K}$. Kysytty: spektrin huipun aallonpituus $\lambda_\text{max}$.
- Ratkaisu 2: **Periaate.** Spektrin huippu riippuu vain lämpötilasta (Wienin siirtymälaki). Oletetaan, että kappale on musta kappale.
- Ratkaisu 3: **Kaava.** $\lambda_\text{max}T=b\;\Rightarrow\;\lambda_\text{max}=\dfrac{b}{T}$
- Ratkaisu 4: **Muunnokset.** Lämpötila on valmiiksi kelvineinä. Tulos muunnetaan nanometreiksi.
- Ratkaisu 5: **Laskeminen.** $\lambda_\text{max}=\dfrac{2{,}898\cdot10^{-3}\,\text{m}\cdot\text{K}}{ {{T}}\,\text{K}}$
- Ratkaisu 6: **Vastaus.** $\lambda_\text{max}={{a}}\,\text{nm}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Mitä kuumempi tähti, sitä lyhyempi on huipun aallonpituus.
- Virhepalaute aallonpituus-kertaluku (`b / T * 1000000`): Tarkista kymmenpotenssit: lämpötila on tuhansia kelvinejä, ja $1\,\text{nm}=10^{-9}\,\text{m}$.

### lampotila

**Esimerkki:** Tähden spektrin huippu on aallonpituudella $619{,}3\,\text{nm}$. Mikä on tähden pintalämpötila? Vastaa yksikössä $\text{K}$.

**Vastaus:** 4679 (yksikkö: K)

**Suomi** (Wienin siirtymälaki)

- Tilanne (tahti): Tähden spektrin huippu on aallonpituudella ${{lam}}\,\text{nm}$.
- Kysymys: Mikä on tähden pintalämpötila? Vastaa yksikössä $\text{K}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $\lambda_\text{max}={{lam}}\,\text{nm}$, $b=2{,}898\cdot10^{-3}\,\text{m}\cdot\text{K}$. Kysytty: pintalämpötila $T$.
- Ratkaisu 2: **Periaate.** Mustan kappaleen spektrin huipun aallonpituus riippuu vain pintalämpötilasta (Wienin siirtymälaki). Kappale oletetaan mustaksi kappaleeksi.
- Ratkaisu 3: **Kaava.** $\lambda_\text{max}T=b\;\Rightarrow\; T=\dfrac{b}{\lambda_\text{max}}$
- Ratkaisu 4: **Muunnokset.** Aallonpituus on nanometreinä: $1\,\text{nm}=10^{-9}\,\text{m}$.
- Ratkaisu 5: **Sijoitus.** $T=\dfrac{2{,}898\cdot10^{-3}\,\text{m}\cdot\text{K}}{ {{lam}}\cdot10^{-9}\,\text{m}}$
- Ratkaisu 6: **Vastaus.** $T={{a}}\,\text{K}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Lyhyempi huipun aallonpituus tarkoittaa kuumempaa tähteä.
- Virhepalaute lampotila-kertaluku (`b / lam`): Tarkista kymmenpotenssi: $1\,\text{nm}=10^{-9}\,\text{m}$.

**English** (Wien's displacement law)

- Tilanne (tahti): The peak of a star's spectrum is at the wavelength ${{lam}}\,\text{nm}$.
- Kysymys: What is the surface temperature of the star? Answer in $\text{K}$.
- Ratkaisu 1: **Given and asked.** Given: $\lambda_\text{max}={{lam}}\,\text{nm}$, $b=2.898\cdot10^{-3}\,\text{m}\cdot\text{K}$. Asked: the surface temperature $T$.
- Ratkaisu 2: **Principle.** The wavelength of the peak of a black-body spectrum depends only on the surface temperature (Wien's displacement law). The object is assumed to be a black body.
- Ratkaisu 3: **Formula.** $\lambda_\text{max}T=b\;\Rightarrow\; T=\dfrac{b}{\lambda_\text{max}}$
- Ratkaisu 4: **Conversions.** The wavelength is in nanometres: $1\,\text{nm}=10^{-9}\,\text{m}$.
- Ratkaisu 5: **Substitution.** $T=\dfrac{2.898\cdot10^{-3}\,\text{m}\cdot\text{K}}{ {{lam}}\cdot10^{-9}\,\text{m}}$
- Ratkaisu 6: **Answer.** $T={{a}}\,\text{K}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** A shorter peak wavelength means a hotter star.
- Virhepalaute lampotila-kertaluku (`b / lam`): Check the power of ten: $1\,\text{nm}=10^{-9}\,\text{m}$.

**Selkosuomi** (Wienin siirtymälaki)

- Tilanne (tahti): Tähden spektrin huippu on aallonpituudella ${{lam}}\,\text{nm}$.
- Kysymys: Mikä on tähden pintalämpötila? Vastaa yksikössä $\text{K}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $\lambda_\text{max}={{lam}}\,\text{nm}$, $b=2{,}898\cdot10^{-3}\,\text{m}\cdot\text{K}$. Kysytty: pintalämpötila $T$.
- Ratkaisu 2: **Periaate.** Spektrin huippu riippuu vain lämpötilasta (Wienin siirtymälaki). Oletetaan, että kappale on musta kappale.
- Ratkaisu 3: **Kaava.** $\lambda_\text{max}T=b\;\Rightarrow\; T=\dfrac{b}{\lambda_\text{max}}$
- Ratkaisu 4: **Muunnokset.** Aallonpituus on nanometreinä: $1\,\text{nm}=10^{-9}\,\text{m}$.
- Ratkaisu 5: **Laskeminen.** $T=\dfrac{2{,}898\cdot10^{-3}\,\text{m}\cdot\text{K}}{ {{lam}}\cdot10^{-9}\,\text{m}}$
- Ratkaisu 6: **Vastaus.** $T={{a}}\,\text{K}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Mitä lyhyempi aallonpituus, sitä kuumempi tähti.
- Virhepalaute lampotila-kertaluku (`b / lam`): Tarkista kymmenpotenssi: $1\,\text{nm}=10^{-9}\,\text{m}$.

### celsius

**Esimerkki:** Hehkuvan rautakappaleen pinnan lämpötila on $747\,{}^\circ\text{C}$. Millä aallonpituudella säteilyn spektrin huippu on? Vastaa yksikössä $\mu\text{m}$.

**Vastaus:** 2,84 (yksikkö: µm)

**Suomi** (Wienin siirtymälaki)

- Tilanne (hehku): Hehkuvan rautakappaleen pinnan lämpötila on ${{t}}\,{}^\circ\text{C}$.
- Tilanne (laava): Laavavirran pinnan lämpötila on ${{t}}\,{}^\circ\text{C}$.
- Kysymys: Millä aallonpituudella säteilyn spektrin huippu on? Vastaa yksikössä $\mu\text{m}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $t={{t}}\,{}^\circ\text{C}$, $b=2{,}898\cdot10^{-3}\,\text{m}\cdot\text{K}$. Kysytty: spektrin huipun aallonpituus $\lambda_\text{max}$.
- Ratkaisu 2: **Periaate.** Mustan kappaleen spektrin huipun aallonpituus riippuu vain pintalämpötilasta (Wienin siirtymälaki). Kappale oletetaan mustaksi kappaleeksi.
- Ratkaisu 3: **Kaava.** $\lambda_\text{max}T=b\;\Rightarrow\;\lambda_\text{max}=\dfrac{b}{T}$
- Ratkaisu 4: **Muunnokset.** Laki vaatii absoluuttisen lämpötilan: $T=({{t}}+273{,}15)\,\text{K}$.
- Ratkaisu 5: **Sijoitus.** $\lambda_\text{max}=\dfrac{2{,}898\cdot10^{-3}\,\text{m}\cdot\text{K}}{({{t}}+273{,}15)\,\text{K}}$
- Ratkaisu 6: **Vastaus.** $\lambda_\text{max}={{a}}\,\mu\text{m}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Huippu on infrapuna-alueella, vaikka kappale hehkuu näkyvästi.
- Virhepalaute celsius-celsius (`b / t * 1000000`): Celsiusasteet muunnetaan ensin kelvineiksi.

**English** (Wien's displacement law)

- Tilanne (hehku): The surface temperature of a glowing piece of iron is ${{t}}\,{}^\circ\text{C}$.
- Tilanne (laava): The surface temperature of a lava flow is ${{t}}\,{}^\circ\text{C}$.
- Kysymys: At what wavelength is the peak of the radiation spectrum? Answer in $\mu\text{m}$.
- Ratkaisu 1: **Given and asked.** Given: $t={{t}}\,{}^\circ\text{C}$, $b=2.898\cdot10^{-3}\,\text{m}\cdot\text{K}$. Asked: the peak wavelength $\lambda_\text{max}$.
- Ratkaisu 2: **Principle.** The wavelength of the peak of a black-body spectrum depends only on the surface temperature (Wien's displacement law). The object is assumed to be a black body.
- Ratkaisu 3: **Formula.** $\lambda_\text{max}T=b\;\Rightarrow\;\lambda_\text{max}=\dfrac{b}{T}$
- Ratkaisu 4: **Conversions.** The law requires the absolute temperature: $T=({{t}}+273.15)\,\text{K}$.
- Ratkaisu 5: **Substitution.** $\lambda_\text{max}=\dfrac{2.898\cdot10^{-3}\,\text{m}\cdot\text{K}}{({{t}}+273.15)\,\text{K}}$
- Ratkaisu 6: **Answer.** $\lambda_\text{max}={{a}}\,\mu\text{m}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The peak is in the infrared region although the object glows visibly.
- Virhepalaute celsius-celsius (`b / t * 1000000`): Convert degrees Celsius to kelvins first.

**Selkosuomi** (Wienin siirtymälaki)

- Tilanne (hehku): Hehkuvan rautakappaleen pinnan lämpötila on ${{t}}\,{}^\circ\text{C}$.
- Tilanne (laava): Laavavirran pinnan lämpötila on ${{t}}\,{}^\circ\text{C}$.
- Kysymys: Millä aallonpituudella säteilyn spektrin huippu on? Vastaa yksikössä $\mu\text{m}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $t={{t}}\,{}^\circ\text{C}$, $b=2{,}898\cdot10^{-3}\,\text{m}\cdot\text{K}$. Kysytty: spektrin huipun aallonpituus $\lambda_\text{max}$.
- Ratkaisu 2: **Periaate.** Spektrin huippu riippuu vain lämpötilasta (Wienin siirtymälaki). Oletetaan, että kappale on musta kappale.
- Ratkaisu 3: **Kaava.** $\lambda_\text{max}T=b\;\Rightarrow\;\lambda_\text{max}=\dfrac{b}{T}$
- Ratkaisu 4: **Muunnokset.** Lämpötila muutetaan kelvineiksi: $T=({{t}}+273{,}15)\,\text{K}$.
- Ratkaisu 5: **Laskeminen.** $\lambda_\text{max}=\dfrac{2{,}898\cdot10^{-3}\,\text{m}\cdot\text{K}}{({{t}}+273{,}15)\,\text{K}}$
- Ratkaisu 6: **Vastaus.** $\lambda_\text{max}={{a}}\,\mu\text{m}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Huippu on infrapunassa, vaikka kappale hehkuu näkyvää valoa.
- Virhepalaute celsius-celsius (`b / t * 1000000`): Celsiusasteet muunnetaan ensin kelvineiksi.

## 11. Aallonpituus hilakokeesta (fy7-13, `fy7-r-hila`)

### ensimmainen

![ensimmainen](../../../assets/pics/fy7/fy7-13-setup.webp)

**Esimerkki:** Laservalo kulkee kohtisuorasti hilan läpi. Hilavakio on $1{,}92\,\mu\text{m}$, ja varjostin on $2{,}20\,\text{m}$:n päässä hilasta. Ensimmäinen maksimi näkyy $0{,}826\,\text{m}$:n päässä keskimaksimista. Mikä on valon aallonpituus? Vastaa yksikössä $\text{nm}$.

**Vastaus:** 675 (yksikkö: nm)

**Suomi** (Aallonpituus hilakokeesta)

- Tilanne (labra): Laservalo kulkee kohtisuorasti hilan läpi. Hilavakio on ${{d}}\,\mu\text{m}$, ja varjostin on ${{L}}\,\text{m}$:n päässä hilasta.
- Kysymys: Ensimmäinen maksimi näkyy ${{x}}\,\text{m}$:n päässä keskimaksimista. Mikä on valon aallonpituus? Vastaa yksikössä $\text{nm}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $d={{d}}\,\mu\text{m}$, $x={{x}}\,\text{m}$, $L={{L}}\,\text{m}$, $k=1$. Kysytty: aallonpituus $\lambda$.
- Ratkaisu 2: **Periaate.** Hilasta tuleva valo vahvistuu suunnissa, joissa vierekkäisten rakojen matkaero on kokonainen määrä aallonpituuksia. Kulma saadaan varjostimen mitoista.
- Ratkaisu 3: **Kaava.** $\sin\theta=\dfrac{x}{\sqrt{x^2+L^2}}$ ja $d\sin\theta=\lambda\;\Rightarrow\;\lambda=d\sin\theta$
- Ratkaisu 4: **Muunnokset.** $1\,\mu\text{m}=10^{-6}\,\text{m}$. Tulos muunnetaan nanometreiksi.
- Ratkaisu 5: **Sijoitus.** $\lambda=\dfrac{ {{d}}\cdot10^{-6}\,\text{m}\cdot{{x}}\,\text{m}}{\sqrt{({{x}}\,\text{m})^2+({{L}}\,\text{m})^2}}$
- Ratkaisu 6: **Vastaus.** $\lambda={{a}}\,\text{nm}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Tulos on näkyvän valon alueella (noin $380$–$750\,\text{nm}$).
- Virhepalaute ensimmainen-tan (`d * x / L * 1000`): Osamäärä $x:L$ on kulman tangentti. Hilayhtälössä tarvitaan sini.
- Kuvan vaihtoteksti: Laservalo kulkee hilan läpi varjostimelle. Varjostimella näkyy keskimaksimi ja sen kummallakin puolella maksimit. Alempi nuoli merkitsee hilan ja varjostimen etäisyyttä ja pystynuoli maksimien väliä.

**English** (Wavelength from a grating experiment)

- Tilanne (labra): Laser light passes through a grating perpendicularly. The grating constant is ${{d}}\,\mu\text{m}$ and the screen is ${{L}}\,\text{m}$ from the grating.
- Kysymys: The first-order maximum appears ${{x}}\,\text{m}$ from the central maximum. What is the wavelength of the light? Answer in $\text{nm}$.
- Ratkaisu 1: **Given and asked.** Given: $d={{d}}\,\mu\text{m}$, $x={{x}}\,\text{m}$, $L={{L}}\,\text{m}$, $k=1$. Asked: the wavelength $\lambda$.
- Ratkaisu 2: **Principle.** Light from a grating is strengthened in directions where the path difference of adjacent slits is a whole number of wavelengths. The angle follows from the distances on the screen.
- Ratkaisu 3: **Formula.** $\sin\theta=\dfrac{x}{\sqrt{x^2+L^2}}$ and $d\sin\theta=\lambda\;\Rightarrow\;\lambda=d\sin\theta$
- Ratkaisu 4: **Conversions.** $1\,\mu\text{m}=10^{-6}\,\text{m}$. The result is converted to nanometres.
- Ratkaisu 5: **Substitution.** $\lambda=\dfrac{ {{d}}\cdot10^{-6}\,\text{m}\cdot{{x}}\,\text{m}}{\sqrt{({{x}}\,\text{m})^2+({{L}}\,\text{m})^2}}$
- Ratkaisu 6: **Answer.** $\lambda={{a}}\,\text{nm}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The result lies in the range of visible light (about $380$–$750\,\text{nm}$).
- Virhepalaute ensimmainen-tan (`d * x / L * 1000`): The quotient $x:L$ is the tangent of the angle. The grating equation needs the sine.
- Kuvan vaihtoteksti: Laser light passes through a grating onto a screen. The screen shows the central maximum and a maximum on each side. The lower arrow marks the distance from grating to screen, the vertical arrow the separation of the maxima.

**Selkosuomi** (Aallonpituus hilakokeesta)

- Tilanne (labra): Laservalo kulkee hilan läpi kohtisuorasti. Hilavakio on ${{d}}\,\mu\text{m}$, ja varjostin on ${{L}}\,\text{m}$:n päässä hilasta.
- Kysymys: Ensimmäinen maksimi näkyy ${{x}}\,\text{m}$:n päässä keskimaksimista. Mikä on valon aallonpituus? Vastaa yksikössä $\text{nm}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $d={{d}}\,\mu\text{m}$, $x={{x}}\,\text{m}$, $L={{L}}\,\text{m}$, $k=1$. Kysytty: aallonpituus $\lambda$.
- Ratkaisu 2: **Periaate.** Valo vahvistuu suunnissa, joissa vierekkäisten rakojen matkaero on kokonainen määrä aallonpituuksia. Kulma saadaan varjostimen mitoista.
- Ratkaisu 3: **Kaava.** $\sin\theta=\dfrac{x}{\sqrt{x^2+L^2}}$ ja $d\sin\theta=\lambda\;\Rightarrow\;\lambda=d\sin\theta$
- Ratkaisu 4: **Muunnokset.** $1\,\mu\text{m}=10^{-6}\,\text{m}$. Tulos muunnetaan nanometreiksi.
- Ratkaisu 5: **Laskeminen.** $\lambda=\dfrac{ {{d}}\cdot10^{-6}\,\text{m}\cdot{{x}}\,\text{m}}{\sqrt{({{x}}\,\text{m})^2+({{L}}\,\text{m})^2}}$
- Ratkaisu 6: **Vastaus.** $\lambda={{a}}\,\text{nm}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Tulos on näkyvän valon alueella (noin $380$–$750\,\text{nm}$).
- Virhepalaute ensimmainen-tan (`d * x / L * 1000`): Osamäärä $x:L$ on kulman tangentti. Hilayhtälössä tarvitaan sini.
- Kuvan vaihtoteksti: Laservalo kulkee hilan läpi varjostimelle. Keskellä ja molemmilla sivuilla näkyy kirkas kohta. Alanuoli on hilan ja varjostimen väli, pystynuoli maksimien väli.

### toinen

**Esimerkki:** Laservalo kulkee kohtisuorasti hilan läpi. Hilavakio on $1{,}82\,\mu\text{m}$, ja varjostin on $2{,}19\,\text{m}$:n päässä hilasta. Toisen kertaluvun maksimi näkyy $1{,}86\,\text{m}$:n päässä keskimaksimista. Mikä on valon aallonpituus? Vastaa yksikössä $\text{nm}$.

**Vastaus:** 589 (yksikkö: nm)

**Suomi** (Aallonpituus hilakokeesta)

- Tilanne (labra): Laservalo kulkee kohtisuorasti hilan läpi. Hilavakio on ${{d}}\,\mu\text{m}$, ja varjostin on ${{L}}\,\text{m}$:n päässä hilasta.
- Kysymys: Toisen kertaluvun maksimi näkyy ${{x}}\,\text{m}$:n päässä keskimaksimista. Mikä on valon aallonpituus? Vastaa yksikössä $\text{nm}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $d={{d}}\,\mu\text{m}$, $x={{x}}\,\text{m}$, $L={{L}}\,\text{m}$, $k=2$. Kysytty: aallonpituus $\lambda$.
- Ratkaisu 2: **Periaate.** Hilasta tuleva valo vahvistuu suunnissa, joissa vierekkäisten rakojen matkaero on kokonainen määrä aallonpituuksia. Kulma saadaan varjostimen mitoista.
- Ratkaisu 3: **Kaava.** $\sin\theta=\dfrac{x}{\sqrt{x^2+L^2}}$ ja $d\sin\theta=2\lambda\;\Rightarrow\;\lambda=\dfrac{d\sin\theta}{2}$
- Ratkaisu 4: **Muunnokset.** $1\,\mu\text{m}=10^{-6}\,\text{m}$. Tulos muunnetaan nanometreiksi.
- Ratkaisu 5: **Sijoitus.** $\lambda=\dfrac{ {{d}}\cdot10^{-6}\,\text{m}\cdot{{x}}\,\text{m}}{2\sqrt{({{x}}\,\text{m})^2+({{L}}\,\text{m})^2}}$
- Ratkaisu 6: **Vastaus.** $\lambda={{a}}\,\text{nm}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Tulos on näkyvän valon alueella (noin $380$–$750\,\text{nm}$).
- Virhepalaute toinen-tan (`d * x / (2 * L) * 1000`): Osamäärä $x:L$ on kulman tangentti. Hilayhtälössä tarvitaan sini.
- Virhepalaute toinen-kertaluku (`d * x / sqrt(x^2 + L^2) * 1000`): Toisessa kertaluvussa matkaero on kaksi aallonpituutta.

**English** (Wavelength from a grating experiment)

- Tilanne (labra): Laser light passes through a grating perpendicularly. The grating constant is ${{d}}\,\mu\text{m}$ and the screen is ${{L}}\,\text{m}$ from the grating.
- Kysymys: The second-order maximum appears ${{x}}\,\text{m}$ from the central maximum. What is the wavelength of the light? Answer in $\text{nm}$.
- Ratkaisu 1: **Given and asked.** Given: $d={{d}}\,\mu\text{m}$, $x={{x}}\,\text{m}$, $L={{L}}\,\text{m}$, $k=2$. Asked: the wavelength $\lambda$.
- Ratkaisu 2: **Principle.** Light from a grating is strengthened in directions where the path difference of adjacent slits is a whole number of wavelengths. The angle follows from the distances on the screen.
- Ratkaisu 3: **Formula.** $\sin\theta=\dfrac{x}{\sqrt{x^2+L^2}}$ and $d\sin\theta=2\lambda\;\Rightarrow\;\lambda=\dfrac{d\sin\theta}{2}$
- Ratkaisu 4: **Conversions.** $1\,\mu\text{m}=10^{-6}\,\text{m}$. The result is converted to nanometres.
- Ratkaisu 5: **Substitution.** $\lambda=\dfrac{ {{d}}\cdot10^{-6}\,\text{m}\cdot{{x}}\,\text{m}}{2\sqrt{({{x}}\,\text{m})^2+({{L}}\,\text{m})^2}}$
- Ratkaisu 6: **Answer.** $\lambda={{a}}\,\text{nm}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The result lies in the range of visible light (about $380$–$750\,\text{nm}$).
- Virhepalaute toinen-tan (`d * x / (2 * L) * 1000`): The quotient $x:L$ is the tangent of the angle. The grating equation needs the sine.
- Virhepalaute toinen-kertaluku (`d * x / sqrt(x^2 + L^2) * 1000`): In the second order the path difference is two wavelengths.

**Selkosuomi** (Aallonpituus hilakokeesta)

- Tilanne (labra): Laservalo kulkee hilan läpi kohtisuorasti. Hilavakio on ${{d}}\,\mu\text{m}$, ja varjostin on ${{L}}\,\text{m}$:n päässä hilasta.
- Kysymys: Toisen kertaluvun maksimi näkyy ${{x}}\,\text{m}$:n päässä keskimaksimista. Mikä on valon aallonpituus? Vastaa yksikössä $\text{nm}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $d={{d}}\,\mu\text{m}$, $x={{x}}\,\text{m}$, $L={{L}}\,\text{m}$, $k=2$. Kysytty: aallonpituus $\lambda$.
- Ratkaisu 2: **Periaate.** Valo vahvistuu suunnissa, joissa vierekkäisten rakojen matkaero on kokonainen määrä aallonpituuksia. Kulma saadaan varjostimen mitoista.
- Ratkaisu 3: **Kaava.** $\sin\theta=\dfrac{x}{\sqrt{x^2+L^2}}$ ja $d\sin\theta=2\lambda\;\Rightarrow\;\lambda=\dfrac{d\sin\theta}{2}$
- Ratkaisu 4: **Muunnokset.** $1\,\mu\text{m}=10^{-6}\,\text{m}$. Tulos muunnetaan nanometreiksi.
- Ratkaisu 5: **Laskeminen.** $\lambda=\dfrac{ {{d}}\cdot10^{-6}\,\text{m}\cdot{{x}}\,\text{m}}{2\sqrt{({{x}}\,\text{m})^2+({{L}}\,\text{m})^2}}$
- Ratkaisu 6: **Vastaus.** $\lambda={{a}}\,\text{nm}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Tulos on näkyvän valon alueella (noin $380$–$750\,\text{nm}$).
- Virhepalaute toinen-tan (`d * x / (2 * L) * 1000`): Osamäärä $x:L$ on kulman tangentti. Hilayhtälössä tarvitaan sini.
- Virhepalaute toinen-kertaluku (`d * x / sqrt(x^2 + L^2) * 1000`): Toisessa kertaluvussa matkaero on kaksi aallonpituutta.

## 12. Taittumislaki (fy7-10, `fy7-r-snell`)

### kulma

**Esimerkki:** Valo tulee ilmasta veteen ($n_2=1{,}33$) tulokulmassa $63{,}7^\circ$. Mikä on taitekulma? Ilman taitekerroin on $1{,}00$. Vastaa asteina.

**Vastaus:** 42,4 (yksikkö: °)

**Suomi** (Taittumislaki)

- Tilanne (vesi): Valo tulee ilmasta veteen ($n_2={{n2}}$) tulokulmassa ${{a1}}^\circ$.
- Tilanne (lasi): Valo tulee ilmasta lasiin ($n_2={{n2}}$) tulokulmassa ${{a1}}^\circ$.
- Tilanne (timantti): Valo tulee ilmasta timanttiin ($n_2={{n2}}$) tulokulmassa ${{a1}}^\circ$.
- Kysymys: Mikä on taitekulma? Ilman taitekerroin on $1{,}00$. Vastaa asteina.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $\alpha_1={{a1}}^\circ$, $n_1=1{,}00$, $n_2={{n2}}$. Kysytty: taitekulma $\alpha_2$.
- Ratkaisu 2: **Periaate.** Valo taittuu rajapinnassa taittumislain mukaan. Kulmat mitataan pinnan normaalista.
- Ratkaisu 3: **Kaava.** $n_1\sin\alpha_1=n_2\sin\alpha_2\;\Rightarrow\;\sin\alpha_2=\dfrac{n_1}{n_2}\sin\alpha_1$
- Ratkaisu 4: **Muunnokset.** Ei tarvita.
- Ratkaisu 5: **Sijoitus.** $\alpha_2=\arcsin\left(\dfrac{1{,}00}{ {{n2}}}\sin {{a1}}^\circ\right)$
- Ratkaisu 6: **Vastaus.** $\alpha_2={{a}}^\circ$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Valo siirtyy optisesti tiheämpään aineeseen, joten se taittuu kohti normaalia: taitekulma on pienempi kuin tulokulma.
- Virhepalaute kulma-jako (`a1 / n2`): Kulmia ei jaeta suoraan: taittumislaissa verrannollisia ovat kulmien sinit.

**English** (Law of refraction)

- Tilanne (vesi): Light passes from air into water ($n_2={{n2}}$) at an angle of incidence of ${{a1}}^\circ$.
- Tilanne (lasi): Light passes from air into glass ($n_2={{n2}}$) at an angle of incidence of ${{a1}}^\circ$.
- Tilanne (timantti): Light passes from air into diamond ($n_2={{n2}}$) at an angle of incidence of ${{a1}}^\circ$.
- Kysymys: What is the angle of refraction? The refractive index of air is $1.00$. Answer in degrees.
- Ratkaisu 1: **Given and asked.** Given: $\alpha_1={{a1}}^\circ$, $n_1=1.00$, $n_2={{n2}}$. Asked: angle of refraction $\alpha_2$.
- Ratkaisu 2: **Principle.** Light refracts at a boundary according to the law of refraction. The angles are measured from the normal of the surface.
- Ratkaisu 3: **Formula.** $n_1\sin\alpha_1=n_2\sin\alpha_2\;\Rightarrow\;\sin\alpha_2=\dfrac{n_1}{n_2}\sin\alpha_1$
- Ratkaisu 4: **Conversions.** None needed.
- Ratkaisu 5: **Substitution.** $\alpha_2=\arcsin\left(\dfrac{1.00}{ {{n2}}}\sin {{a1}}^\circ\right)$
- Ratkaisu 6: **Answer.** $\alpha_2={{a}}^\circ$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The light enters an optically denser material, so it bends towards the normal: the angle of refraction is smaller than the angle of incidence.
- Virhepalaute kulma-jako (`a1 / n2`): Do not divide the angles: in the law of refraction it is the sines of the angles that are proportional.

**Selkosuomi** (Taittumislaki)

- Tilanne (vesi): Valo tulee ilmasta veteen. Veden taitekerroin on $n_2={{n2}}$. Tulokulma on ${{a1}}^\circ$.
- Tilanne (lasi): Valo tulee ilmasta lasiin. Lasin taitekerroin on $n_2={{n2}}$. Tulokulma on ${{a1}}^\circ$.
- Tilanne (timantti): Valo tulee ilmasta timanttiin. Timantin taitekerroin on $n_2={{n2}}$. Tulokulma on ${{a1}}^\circ$.
- Kysymys: Mikä on taitekulma? Ilman taitekerroin on $1{,}00$. Vastaa asteina.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $\alpha_1={{a1}}^\circ$, $n_1=1{,}00$, $n_2={{n2}}$. Kysytty: taitekulma $\alpha_2$.
- Ratkaisu 2: **Periaate.** Valo muuttaa suuntaa kahden aineen rajalla. Tätä sanotaan taittumiseksi. Kulmat mitataan normaalista eli pinnan kohtisuorasta viivasta.
- Ratkaisu 3: **Kaava.** $n_1\sin\alpha_1=n_2\sin\alpha_2\;\Rightarrow\;\sin\alpha_2=\dfrac{n_1}{n_2}\sin\alpha_1$
- Ratkaisu 4: **Muunnokset.** Ei tarvita.
- Ratkaisu 5: **Sijoitus.** $\alpha_2=\arcsin\left(\dfrac{1{,}00}{ {{n2}}}\sin {{a1}}^\circ\right)$
- Ratkaisu 6: **Vastaus.** $\alpha_2={{a}}^\circ$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Aine on optisesti tiheämpi kuin ilma. Siksi valo taittuu kohti normaalia, ja taitekulma on pienempi kuin tulokulma.
- Virhepalaute kulma-jako (`a1 / n2`): Kulmia ei jaeta suoraan: taittumislaissa verrannollisia ovat kulmien sinit.

### kerroin

**Esimerkki:** Valonsäde tulee ilmasta ($n_1=1{,}00$) läpinäkyvään aineeseen. Tulokulma on $45{,}1^\circ$ ja taitekulma $32{,}1^\circ$. Mikä on aineen taitekerroin?

**Vastaus:** 1,33 (yksikkö: 1)

**Suomi** (Taittumislaki)

- Tilanne (koe): Valonsäde tulee ilmasta ($n_1=1{,}00$) läpinäkyvään aineeseen. Tulokulma on ${{a1}}^\circ$ ja taitekulma ${{a2}}^\circ$.
- Kysymys: Mikä on aineen taitekerroin?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $\alpha_1={{a1}}^\circ$, $\alpha_2={{a2}}^\circ$, $n_1=1{,}00$. Kysytty: taitekerroin $n_2$.
- Ratkaisu 2: **Periaate.** Valo taittuu rajapinnassa taittumislain mukaan. Kulmat mitataan pinnan normaalista.
- Ratkaisu 3: **Kaava.** $n_1\sin\alpha_1=n_2\sin\alpha_2\;\Rightarrow\; n_2=n_1\dfrac{\sin\alpha_1}{\sin\alpha_2}$
- Ratkaisu 4: **Muunnokset.** Ei tarvita.
- Ratkaisu 5: **Sijoitus.** $n_2=1{,}00\cdot\dfrac{\sin {{a1}}^\circ}{\sin {{a2}}^\circ}$
- Ratkaisu 6: **Vastaus.** $n_2={{a}}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Aineen taitekerroin on suurempi kuin ilman, joten taitekulma on pienempi kuin tulokulma ja $n_2>1$.
- Virhepalaute kerroin-jako (`a1 / a2`): Kerroin ei ole kulmien suhde: taittumislaissa verrannollisia ovat kulmien sinit.

**English** (Law of refraction)

- Tilanne (koe): A light ray passes from air ($n_1=1.00$) into a transparent material. The angle of incidence is ${{a1}}^\circ$ and the angle of refraction ${{a2}}^\circ$.
- Kysymys: What is the refractive index of the material?
- Ratkaisu 1: **Given and asked.** Given: $\alpha_1={{a1}}^\circ$, $\alpha_2={{a2}}^\circ$, $n_1=1.00$. Asked: refractive index $n_2$.
- Ratkaisu 2: **Principle.** Light refracts at a boundary according to the law of refraction. The angles are measured from the normal of the surface.
- Ratkaisu 3: **Formula.** $n_1\sin\alpha_1=n_2\sin\alpha_2\;\Rightarrow\; n_2=n_1\dfrac{\sin\alpha_1}{\sin\alpha_2}$
- Ratkaisu 4: **Conversions.** None needed.
- Ratkaisu 5: **Substitution.** $n_2=1.00\cdot\dfrac{\sin {{a1}}^\circ}{\sin {{a2}}^\circ}$
- Ratkaisu 6: **Answer.** $n_2={{a}}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The material has a larger refractive index than air, so the angle of refraction is smaller than the angle of incidence and $n_2>1$.
- Virhepalaute kerroin-jako (`a1 / a2`): The index is not the ratio of the angles: in the law of refraction it is the sines of the angles that are proportional.

**Selkosuomi** (Taittumislaki)

- Tilanne (koe): Valonsäde tulee ilmasta ($n_1=1{,}00$) läpinäkyvään aineeseen. Tulokulma on ${{a1}}^\circ$. Taitekulma on ${{a2}}^\circ$.
- Kysymys: Mikä on aineen taitekerroin?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $\alpha_1={{a1}}^\circ$, $\alpha_2={{a2}}^\circ$, $n_1=1{,}00$. Kysytty: taitekerroin $n_2$.
- Ratkaisu 2: **Periaate.** Valo muuttaa suuntaa kahden aineen rajalla. Tätä sanotaan taittumiseksi. Kulmat mitataan normaalista eli pinnan kohtisuorasta viivasta.
- Ratkaisu 3: **Kaava.** $n_1\sin\alpha_1=n_2\sin\alpha_2\;\Rightarrow\; n_2=n_1\dfrac{\sin\alpha_1}{\sin\alpha_2}$
- Ratkaisu 4: **Muunnokset.** Ei tarvita.
- Ratkaisu 5: **Sijoitus.** $n_2=1{,}00\cdot\dfrac{\sin {{a1}}^\circ}{\sin {{a2}}^\circ}$
- Ratkaisu 6: **Vastaus.** $n_2={{a}}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Aineen taitekerroin on suurempi kuin ilman, joten taitekulma on pienempi kuin tulokulma ja $n_2>1$.
- Virhepalaute kerroin-jako (`a1 / a2`): Kerroin ei ole kulmien suhde: taittumislaissa verrannollisia ovat kulmien sinit.
