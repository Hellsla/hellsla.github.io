# FY7:n rutiiniharjoitukset: tekstit, esimerkkivastaukset ja kuvat (työjono 103.7, erä 2)

Tiedosto on koottu pohjista (`python3 docs/audits/2026-12-22-rutiinit-fy7/tekstit2.py`). Luvut `{{x}}` arvotaan. Erän 2 seitsemän pohjaa (`rutiinit/FY7/`); esimerkit ja kuvat: [OPETTAJALLE-2.md](OPETTAJALLE-2.md).

## 13. Magneettinen voima hiukkaseen (fy7-2, `fy7-r-hiukkasvoima`)

### voima

**Esimerkki:** Protoni liikkuu nopeudella $7370000\,\text{m/s}$ magneettikentässä, jonka vuon tiheys on $0{,}361\,\text{T}$. Nopeuden ja kentän välinen kulma on $57{,}9^\circ$. Protonin varauksen suuruus on $1{,}602\cdot10^{-19}\,\text{C}$. Kuinka suuri magneettinen voima hiukkaseen kohdistuu?

**Vastaus:** 0,000000000000361 (yksikkö: N)

**Suomi** (Magneettinen voima hiukkaseen)

- Tilanne (protoni): Protoni liikkuu nopeudella ${{v}}\,\text{m/s}$ magneettikentässä, jonka vuon tiheys on ${{B}}\,\text{T}$. Nopeuden ja kentän välinen kulma on ${{al}}^\circ$. Protonin varauksen suuruus on $1{,}602\cdot10^{-19}\,\text{C}$.
- Tilanne (elektroni): Elektroni liikkuu nopeudella ${{v}}\,\text{m/s}$ magneettikentässä, jonka vuon tiheys on ${{B}}\,\text{T}$. Nopeuden ja kentän välinen kulma on ${{al}}^\circ$. Elektronin varauksen suuruus on $1{,}602\cdot10^{-19}\,\text{C}$.
- Tilanne (alfa): Alfahiukkanen liikkuu nopeudella ${{v}}\,\text{m/s}$ magneettikentässä, jonka vuon tiheys on ${{B}}\,\text{T}$. Nopeuden ja kentän välinen kulma on ${{al}}^\circ$. Alfahiukkasen varauksen suuruus on $3{,}204\cdot10^{-19}\,\text{C}$.
- Kysymys: Kuinka suuri magneettinen voima hiukkaseen kohdistuu?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $v={{v}}\,\text{m/s}$, $B={{B}}\,\text{T}$, $\alpha={{al}}^\circ$, $|q|={{q}}\,\text{C}$. Kysytty: magneettinen voima $F$.
- Ratkaisu 2: **Periaate.** Magneettinen voima vaikuttaa vain liikkuvaan varaukseen. Sen suuruuteen vaikuttaa vain se nopeuden osa, joka on kohtisuorassa kenttää vastaan.
- Ratkaisu 3: **Kaava.** $F=|q|vB\sin\alpha$
- Ratkaisu 4: **Muunnokset.** Ei tarvita: arvot ovat SI-yksiköissä.
- Ratkaisu 5: **Sijoitus.** $F={{q}}\,\text{C}\cdot{{v}}\,\text{m/s}\cdot{{B}}\,\text{T}\cdot\sin {{al}}^\circ$
- Ratkaisu 6: **Vastaus.** $F={{a}}\,\text{N}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Voima on hyvin pieni, koska hiukkasen varaus on pieni. Hiukkaseen se vaikuttaa silti voimakkaasti, koska hiukkasen massa on vielä pienempi.
- Virhepalaute voima-ei-sin (`q * v * B`): Muista kulma: vain kenttää vastaan kohtisuora nopeuden osa vaikuttaa, joten kaavassa on $\sin\alpha$.
- Virhepalaute voima-cos (`q * v * B * cos(al)`): Kulman $\alpha$ kanssa käytetään siniä, ei kosinia: voima on suurin, kun nopeus on kohtisuorassa kenttää vastaan.

**English** (Magnetic force on a particle)

- Tilanne (protoni): A proton moves at ${{v}}\,\text{m/s}$ in a magnetic field of flux density ${{B}}\,\text{T}$. The angle between the velocity and the field is ${{al}}^\circ$. The magnitude of its charge is $1.602\cdot10^{-19}\,\text{C}$.
- Tilanne (elektroni): An electron moves at ${{v}}\,\text{m/s}$ in a magnetic field of flux density ${{B}}\,\text{T}$. The angle between the velocity and the field is ${{al}}^\circ$. The magnitude of its charge is $1.602\cdot10^{-19}\,\text{C}$.
- Tilanne (alfa): An alpha particle moves at ${{v}}\,\text{m/s}$ in a magnetic field of flux density ${{B}}\,\text{T}$. The angle between the velocity and the field is ${{al}}^\circ$. The magnitude of its charge is $3.204\cdot10^{-19}\,\text{C}$.
- Kysymys: How large is the magnetic force on the particle?
- Ratkaisu 1: **Given and asked.** Given: $v={{v}}\,\text{m/s}$, $B={{B}}\,\text{T}$, $\alpha={{al}}^\circ$, $|q|={{q}}\,\text{C}$. Asked: the magnetic force $F$.
- Ratkaisu 2: **Principle.** The magnetic force acts only on a moving charge. Its size depends only on the part of the velocity that is perpendicular to the field.
- Ratkaisu 3: **Formula.** $F=|q|vB\sin\alpha$
- Ratkaisu 4: **Conversions.** None needed: the values are in SI units.
- Ratkaisu 5: **Substitution.** $F={{q}}\,\text{C}\cdot{{v}}\,\text{m/s}\cdot{{B}}\,\text{T}\cdot\sin {{al}}^\circ$
- Ratkaisu 6: **Answer.** $F={{a}}\,\text{N}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The force is very small because the charge is small. It still affects the particle strongly, because the mass is even smaller.
- Virhepalaute voima-ei-sin (`q * v * B`): Remember the angle: only the part of the velocity perpendicular to the field counts, so the formula has $\sin\alpha$.
- Virhepalaute voima-cos (`q * v * B * cos(al)`): Use the sine of $\alpha$, not the cosine: the force is largest when the velocity is perpendicular to the field.

**Selkosuomi** (Magneettinen voima hiukkaseen)

- Tilanne (protoni): Protoni liikkuu nopeudella ${{v}}\,\text{m/s}$. Magneettivuon tiheys on ${{B}}\,\text{T}$. Nopeuden ja kentän välinen kulma on ${{al}}^\circ$. Protonin varauksen suuruus on $1{,}602\cdot10^{-19}\,\text{C}$.
- Tilanne (elektroni): Elektroni liikkuu nopeudella ${{v}}\,\text{m/s}$. Magneettivuon tiheys on ${{B}}\,\text{T}$. Nopeuden ja kentän välinen kulma on ${{al}}^\circ$. Elektronin varauksen suuruus on $1{,}602\cdot10^{-19}\,\text{C}$.
- Tilanne (alfa): Alfahiukkanen liikkuu nopeudella ${{v}}\,\text{m/s}$. Magneettivuon tiheys on ${{B}}\,\text{T}$. Nopeuden ja kentän välinen kulma on ${{al}}^\circ$. Alfahiukkasen varauksen suuruus on $3{,}204\cdot10^{-19}\,\text{C}$.
- Kysymys: Kuinka suuri magneettinen voima vaikuttaa hiukkaseen?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $v={{v}}\,\text{m/s}$, $B={{B}}\,\text{T}$, $\alpha={{al}}^\circ$, $|q|={{q}}\,\text{C}$. Kysytty: magneettinen voima $F$.
- Ratkaisu 2: **Periaate.** Magneettinen voima vaikuttaa vain liikkuvaan varaukseen. Voimaan vaikuttaa vain nopeuden osa, joka on kohtisuorassa kenttää vastaan (90 asteen kulmassa).
- Ratkaisu 3: **Kaava.** $F=|q|vB\sin\alpha$
- Ratkaisu 4: **Muunnokset.** Ei tarvita. Arvot ovat SI-yksiköissä.
- Ratkaisu 5: **Laskeminen.** $F={{q}}\,\text{C}\cdot{{v}}\,\text{m/s}\cdot{{B}}\,\text{T}\cdot\sin {{al}}^\circ$
- Ratkaisu 6: **Vastaus.** $F={{a}}\,\text{N}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Voima on hyvin pieni, koska varaus on pieni. Hiukkanen on silti hyvin kevyt, joten voima vaikuttaa siihen paljon.
- Virhepalaute voima-ei-sin (`q * v * B`): Muista kulma. Vain kenttää vastaan kohtisuora nopeuden osa vaikuttaa. Siksi kaavassa on $\sin\alpha$.
- Virhepalaute voima-cos (`q * v * B * cos(al)`): Käytä kulman $\alpha$ siniä, älä kosinia. Voima on suurin, kun nopeus on kohtisuorassa kenttää vastaan.

### nopeus

**Esimerkki:** Magneettikentässä, jonka vuon tiheys on $0{,}504\,\text{T}$, protoniin kohdistuu magneettinen voima $0{,}000000000000532\,\text{N}$. Nopeuden ja kentän välinen kulma on $28{,}9^\circ$. Protonin varauksen suuruus on $1{,}602\cdot10^{-19}\,\text{C}$. Mikä on hiukkasen nopeus? Vastaa yksikössä $\text{m/s}$.

**Vastaus:** 6820000 (yksikkö: m/s)

**Suomi** (Magneettinen voima hiukkaseen)

- Tilanne (protoni): Magneettikentässä, jonka vuon tiheys on ${{B}}\,\text{T}$, protoniin kohdistuu magneettinen voima ${{F}}\,\text{N}$. Nopeuden ja kentän välinen kulma on ${{al}}^\circ$. Protonin varauksen suuruus on $1{,}602\cdot10^{-19}\,\text{C}$.
- Tilanne (elektroni): Magneettikentässä, jonka vuon tiheys on ${{B}}\,\text{T}$, elektroniin kohdistuu magneettinen voima ${{F}}\,\text{N}$. Nopeuden ja kentän välinen kulma on ${{al}}^\circ$. Elektronin varauksen suuruus on $1{,}602\cdot10^{-19}\,\text{C}$.
- Tilanne (alfa): Magneettikentässä, jonka vuon tiheys on ${{B}}\,\text{T}$, alfahiukkaseen kohdistuu magneettinen voima ${{F}}\,\text{N}$. Nopeuden ja kentän välinen kulma on ${{al}}^\circ$. Alfahiukkasen varauksen suuruus on $3{,}204\cdot10^{-19}\,\text{C}$.
- Kysymys: Mikä on hiukkasen nopeus? Vastaa yksikössä $\text{m/s}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $F={{F}}\,\text{N}$, $B={{B}}\,\text{T}$, $\alpha={{al}}^\circ$, $|q|={{q}}\,\text{C}$. Kysytty: hiukkasen nopeus $v$.
- Ratkaisu 2: **Periaate.** Magneettinen voima vaikuttaa vain liikkuvaan varaukseen. Sen suuruuteen vaikuttaa vain se nopeuden osa, joka on kohtisuorassa kenttää vastaan.
- Ratkaisu 3: **Kaava.** $F=|q|vB\sin\alpha\;\Rightarrow\; v=\dfrac{F}{|q|B\sin\alpha}$
- Ratkaisu 4: **Muunnokset.** Ei tarvita: arvot ovat SI-yksiköissä.
- Ratkaisu 5: **Sijoitus.** $v=\dfrac{ {{F}}\,\text{N}}{|q|B\sin {{al}}^\circ}$, missä $|q|B={{q}}\,\text{C}\cdot{{B}}\,\text{T}$.
- Ratkaisu 6: **Vastaus.** $v={{a}}\,\text{m/s}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Nopeus on selvästi valon nopeutta pienempi.
- Virhepalaute nopeus-ei-sin (`F / (q * B)`): Muista kulma: vain kenttää vastaan kohtisuora nopeuden osa vaikuttaa, joten kaavassa on $\sin\alpha$.
- Virhepalaute nopeus-cos (`F / (q * B * cos(al))`): Kulman $\alpha$ kanssa käytetään siniä, ei kosinia: voima on suurin, kun nopeus on kohtisuorassa kenttää vastaan.

**English** (Magnetic force on a particle)

- Tilanne (protoni): A proton is in a magnetic field of flux density ${{B}}\,\text{T}$, and a magnetic force of ${{F}}\,\text{N}$ acts on it. The angle between the velocity and the field is ${{al}}^\circ$. The magnitude of its charge is $1.602\cdot10^{-19}\,\text{C}$.
- Tilanne (elektroni): An electron is in a magnetic field of flux density ${{B}}\,\text{T}$, and a magnetic force of ${{F}}\,\text{N}$ acts on it. The angle between the velocity and the field is ${{al}}^\circ$. The magnitude of its charge is $1.602\cdot10^{-19}\,\text{C}$.
- Tilanne (alfa): An alpha particle is in a magnetic field of flux density ${{B}}\,\text{T}$, and a magnetic force of ${{F}}\,\text{N}$ acts on it. The angle between the velocity and the field is ${{al}}^\circ$. The magnitude of its charge is $3.204\cdot10^{-19}\,\text{C}$.
- Kysymys: What is the speed of the particle? Answer in $\text{m/s}$.
- Ratkaisu 1: **Given and asked.** Given: $F={{F}}\,\text{N}$, $B={{B}}\,\text{T}$, $\alpha={{al}}^\circ$, $|q|={{q}}\,\text{C}$. Asked: the speed $v$ of the particle.
- Ratkaisu 2: **Principle.** The magnetic force acts only on a moving charge. Its size depends only on the part of the velocity that is perpendicular to the field.
- Ratkaisu 3: **Formula.** $F=|q|vB\sin\alpha\;\Rightarrow\; v=\dfrac{F}{|q|B\sin\alpha}$
- Ratkaisu 4: **Conversions.** None needed: the values are in SI units.
- Ratkaisu 5: **Substitution.** $v=\dfrac{ {{F}}\,\text{N}}{|q|B\sin {{al}}^\circ}$, where $|q|B={{q}}\,\text{C}\cdot{{B}}\,\text{T}$.
- Ratkaisu 6: **Answer.** $v={{a}}\,\text{m/s}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The speed is well below the speed of light.
- Virhepalaute nopeus-ei-sin (`F / (q * B)`): Remember the angle: only the part of the velocity perpendicular to the field counts, so the formula has $\sin\alpha$.
- Virhepalaute nopeus-cos (`F / (q * B * cos(al))`): Use the sine of $\alpha$, not the cosine: the force is largest when the velocity is perpendicular to the field.

**Selkosuomi** (Magneettinen voima hiukkaseen)

- Tilanne (protoni): Protoni on magneettikentässä. Magneettivuon tiheys on ${{B}}\,\text{T}$. Hiukkaseen vaikuttaa magneettinen voima ${{F}}\,\text{N}$. Nopeuden ja kentän välinen kulma on ${{al}}^\circ$. Protonin varauksen suuruus on $1{,}602\cdot10^{-19}\,\text{C}$.
- Tilanne (elektroni): Elektroni on magneettikentässä. Magneettivuon tiheys on ${{B}}\,\text{T}$. Hiukkaseen vaikuttaa magneettinen voima ${{F}}\,\text{N}$. Nopeuden ja kentän välinen kulma on ${{al}}^\circ$. Elektronin varauksen suuruus on $1{,}602\cdot10^{-19}\,\text{C}$.
- Tilanne (alfa): Alfahiukkanen on magneettikentässä. Magneettivuon tiheys on ${{B}}\,\text{T}$. Hiukkaseen vaikuttaa magneettinen voima ${{F}}\,\text{N}$. Nopeuden ja kentän välinen kulma on ${{al}}^\circ$. Alfahiukkasen varauksen suuruus on $3{,}204\cdot10^{-19}\,\text{C}$.
- Kysymys: Mikä on hiukkasen nopeus? Vastaa yksikössä $\text{m/s}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $F={{F}}\,\text{N}$, $B={{B}}\,\text{T}$, $\alpha={{al}}^\circ$, $|q|={{q}}\,\text{C}$. Kysytty: hiukkasen nopeus $v$.
- Ratkaisu 2: **Periaate.** Magneettinen voima vaikuttaa vain liikkuvaan varaukseen. Voimaan vaikuttaa vain nopeuden osa, joka on kohtisuorassa kenttää vastaan (90 asteen kulmassa).
- Ratkaisu 3: **Kaava.** $F=|q|vB\sin\alpha\;\Rightarrow\; v=\dfrac{F}{|q|B\sin\alpha}$
- Ratkaisu 4: **Muunnokset.** Ei tarvita. Arvot ovat SI-yksiköissä.
- Ratkaisu 5: **Laskeminen.** $v=\dfrac{ {{F}}\,\text{N}}{|q|B\sin {{al}}^\circ}$. Tässä $|q|B={{q}}\,\text{C}\cdot{{B}}\,\text{T}$.
- Ratkaisu 6: **Vastaus.** $v={{a}}\,\text{m/s}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Nopeus on selvästi pienempi kuin valon nopeus.
- Virhepalaute nopeus-ei-sin (`F / (q * B)`): Muista kulma. Vain kenttää vastaan kohtisuora nopeuden osa vaikuttaa. Siksi kaavassa on $\sin\alpha$.
- Virhepalaute nopeus-cos (`F / (q * B * cos(al))`): Käytä kulman $\alpha$ siniä, älä kosinia. Voima on suurin, kun nopeus on kohtisuorassa kenttää vastaan.

### kentta

**Esimerkki:** Protoni liikkuu nopeudella $14100000\,\text{m/s}$ magneettikentässä, ja siihen kohdistuu magneettinen voima $0{,}000000000000917\,\text{N}$. Nopeuden ja kentän välinen kulma on $60{,}7^\circ$. Protonin varauksen suuruus on $1{,}602\cdot10^{-19}\,\text{C}$. Mikä on magneettivuon tiheys?

**Vastaus:** 0,466 (yksikkö: T)

**Suomi** (Magneettinen voima hiukkaseen)

- Tilanne (protoni): Protoni liikkuu nopeudella ${{v}}\,\text{m/s}$ magneettikentässä, ja siihen kohdistuu magneettinen voima ${{F}}\,\text{N}$. Nopeuden ja kentän välinen kulma on ${{al}}^\circ$. Protonin varauksen suuruus on $1{,}602\cdot10^{-19}\,\text{C}$.
- Tilanne (elektroni): Elektroni liikkuu nopeudella ${{v}}\,\text{m/s}$ magneettikentässä, ja siihen kohdistuu magneettinen voima ${{F}}\,\text{N}$. Nopeuden ja kentän välinen kulma on ${{al}}^\circ$. Elektronin varauksen suuruus on $1{,}602\cdot10^{-19}\,\text{C}$.
- Tilanne (alfa): Alfahiukkanen liikkuu nopeudella ${{v}}\,\text{m/s}$ magneettikentässä, ja siihen kohdistuu magneettinen voima ${{F}}\,\text{N}$. Nopeuden ja kentän välinen kulma on ${{al}}^\circ$. Alfahiukkasen varauksen suuruus on $3{,}204\cdot10^{-19}\,\text{C}$.
- Kysymys: Mikä on magneettivuon tiheys?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $F={{F}}\,\text{N}$, $v={{v}}\,\text{m/s}$, $\alpha={{al}}^\circ$, $|q|={{q}}\,\text{C}$. Kysytty: magneettivuon tiheys $B$.
- Ratkaisu 2: **Periaate.** Magneettinen voima vaikuttaa vain liikkuvaan varaukseen. Sen suuruuteen vaikuttaa vain se nopeuden osa, joka on kohtisuorassa kenttää vastaan.
- Ratkaisu 3: **Kaava.** $F=|q|vB\sin\alpha\;\Rightarrow\; B=\dfrac{F}{|q|v\sin\alpha}$
- Ratkaisu 4: **Muunnokset.** Ei tarvita: arvot ovat SI-yksiköissä.
- Ratkaisu 5: **Sijoitus.** $B=\dfrac{ {{F}}\,\text{N}}{|q|v\sin {{al}}^\circ}$, missä $|q|v={{q}}\,\text{C}$ $\cdot\;{{v}}\,\text{m/s}$.
- Ratkaisu 6: **Vastaus.** $B={{a}}\,\text{T}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Tällainen kenttä saadaan aikaan sähkömagneetilla tai voimakkaalla kestomagneetilla.
- Virhepalaute kentta-ei-sin (`F / (q * v)`): Muista kulma: vain kenttää vastaan kohtisuora nopeuden osa vaikuttaa, joten kaavassa on $\sin\alpha$.
- Virhepalaute kentta-cos (`F / (q * v * cos(al))`): Kulman $\alpha$ kanssa käytetään siniä, ei kosinia: voima on suurin, kun nopeus on kohtisuorassa kenttää vastaan.

**English** (Magnetic force on a particle)

- Tilanne (protoni): A proton moves at ${{v}}\,\text{m/s}$ in a magnetic field, and a force of ${{F}}\,\text{N}$ acts on it. The angle between the velocity and the field is ${{al}}^\circ$. The magnitude of its charge is $1.602\cdot10^{-19}\,\text{C}$.
- Tilanne (elektroni): An electron moves at ${{v}}\,\text{m/s}$ in a magnetic field, and a force of ${{F}}\,\text{N}$ acts on it. The angle between the velocity and the field is ${{al}}^\circ$. The magnitude of its charge is $1.602\cdot10^{-19}\,\text{C}$.
- Tilanne (alfa): An alpha particle moves at ${{v}}\,\text{m/s}$ in a magnetic field, and a force of ${{F}}\,\text{N}$ acts on it. The angle between the velocity and the field is ${{al}}^\circ$. The magnitude of its charge is $3.204\cdot10^{-19}\,\text{C}$.
- Kysymys: What is the magnetic flux density?
- Ratkaisu 1: **Given and asked.** Given: $F={{F}}\,\text{N}$, $v={{v}}\,\text{m/s}$, $\alpha={{al}}^\circ$, $|q|={{q}}\,\text{C}$. Asked: the magnetic flux density $B$.
- Ratkaisu 2: **Principle.** The magnetic force acts only on a moving charge. Its size depends only on the part of the velocity that is perpendicular to the field.
- Ratkaisu 3: **Formula.** $F=|q|vB\sin\alpha\;\Rightarrow\; B=\dfrac{F}{|q|v\sin\alpha}$
- Ratkaisu 4: **Conversions.** None needed: the values are in SI units.
- Ratkaisu 5: **Substitution.** $B=\dfrac{ {{F}}\,\text{N}}{|q|v\sin {{al}}^\circ}$, where $|q|v={{q}}\,\text{C}$ $\cdot\;{{v}}\,\text{m/s}$.
- Ratkaisu 6: **Answer.** $B={{a}}\,\text{T}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** Such a field can be produced with an electromagnet or a strong permanent magnet.
- Virhepalaute kentta-ei-sin (`F / (q * v)`): Remember the angle: only the part of the velocity perpendicular to the field counts, so the formula has $\sin\alpha$.
- Virhepalaute kentta-cos (`F / (q * v * cos(al))`): Use the sine of $\alpha$, not the cosine: the force is largest when the velocity is perpendicular to the field.

**Selkosuomi** (Magneettinen voima hiukkaseen)

- Tilanne (protoni): Protoni liikkuu nopeudella ${{v}}\,\text{m/s}$. Siihen vaikuttaa magneettinen voima ${{F}}\,\text{N}$. Nopeuden ja kentän välinen kulma on ${{al}}^\circ$. Protonin varauksen suuruus on $1{,}602\cdot10^{-19}\,\text{C}$.
- Tilanne (elektroni): Elektroni liikkuu nopeudella ${{v}}\,\text{m/s}$. Siihen vaikuttaa magneettinen voima ${{F}}\,\text{N}$. Nopeuden ja kentän välinen kulma on ${{al}}^\circ$. Elektronin varauksen suuruus on $1{,}602\cdot10^{-19}\,\text{C}$.
- Tilanne (alfa): Alfahiukkanen liikkuu nopeudella ${{v}}\,\text{m/s}$. Siihen vaikuttaa magneettinen voima ${{F}}\,\text{N}$. Nopeuden ja kentän välinen kulma on ${{al}}^\circ$. Alfahiukkasen varauksen suuruus on $3{,}204\cdot10^{-19}\,\text{C}$.
- Kysymys: Mikä on magneettivuon tiheys?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $F={{F}}\,\text{N}$, $v={{v}}\,\text{m/s}$, $\alpha={{al}}^\circ$, $|q|={{q}}\,\text{C}$. Kysytty: magneettivuon tiheys $B$.
- Ratkaisu 2: **Periaate.** Magneettinen voima vaikuttaa vain liikkuvaan varaukseen. Voimaan vaikuttaa vain nopeuden osa, joka on kohtisuorassa kenttää vastaan (90 asteen kulmassa).
- Ratkaisu 3: **Kaava.** $F=|q|vB\sin\alpha\;\Rightarrow\; B=\dfrac{F}{|q|v\sin\alpha}$
- Ratkaisu 4: **Muunnokset.** Ei tarvita. Arvot ovat SI-yksiköissä.
- Ratkaisu 5: **Laskeminen.** $B=\dfrac{ {{F}}\,\text{N}}{|q|v\sin {{al}}^\circ}$. Tässä $|q|v={{q}}\,\text{C}$ $\cdot\;{{v}}\,\text{m/s}$.
- Ratkaisu 6: **Vastaus.** $B={{a}}\,\text{T}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Sähkömagneetti tai vahva magneetti saa aikaan tällaisen kentän.
- Virhepalaute kentta-ei-sin (`F / (q * v)`): Muista kulma. Vain kenttää vastaan kohtisuora nopeuden osa vaikuttaa. Siksi kaavassa on $\sin\alpha$.
- Virhepalaute kentta-cos (`F / (q * v * cos(al))`): Käytä kulman $\alpha$ siniä, älä kosinia. Voima on suurin, kun nopeus on kohtisuorassa kenttää vastaan.

## 14. Kierrosaika magneettikentässä (fy7-2, `fy7-r-kiertoaika`)

### aika

**Esimerkki:** Protoni kiertää ympyrärataa magneettikentässä, jonka vuon tiheys on $0{,}902\,\text{T}$. Sen nopeus on kohtisuorassa kenttää vastaan. Hiukkasen massa on $1{,}673\cdot10^{-27}\,\text{kg}$ ja varauksen suuruus $1{,}602\cdot10^{-19}\,\text{C}$. Kuinka kauan yksi kierros kestää? Vastaa yksikössä $\text{ns}$.

**Vastaus:** 72,7 (yksikkö: ns)

**Suomi** (Kierrosaika magneettikentässä)

- Tilanne (protoni): Protoni kiertää ympyrärataa magneettikentässä, jonka vuon tiheys on ${{B}}\,\text{T}$. Sen nopeus on kohtisuorassa kenttää vastaan. Hiukkasen massa on $1{,}673\cdot10^{-27}\,\text{kg}$ ja varauksen suuruus $1{,}602\cdot10^{-19}\,\text{C}$.
- Tilanne (elektroni): Elektroni kiertää ympyrärataa magneettikentässä, jonka vuon tiheys on ${{B}}\,\text{T}$. Sen nopeus on kohtisuorassa kenttää vastaan. Hiukkasen massa on $9{,}109\cdot10^{-31}\,\text{kg}$ ja varauksen suuruus $1{,}602\cdot10^{-19}\,\text{C}$.
- Tilanne (alfa): Alfahiukkanen kiertää ympyrärataa magneettikentässä, jonka vuon tiheys on ${{B}}\,\text{T}$. Sen nopeus on kohtisuorassa kenttää vastaan. Hiukkasen massa on $6{,}645\cdot10^{-27}\,\text{kg}$ ja varauksen suuruus $3{,}204\cdot10^{-19}\,\text{C}$.
- Kysymys: Kuinka kauan yksi kierros kestää? Vastaa yksikössä $\text{ns}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $B={{B}}\,\text{T}$, $m={{m}}\,\text{kg}$, $|q|={{q}}\,\text{C}$. Kysytty: kierrosaika $T$.
- Ratkaisu 2: **Periaate.** Magneettinen voima pitää hiukkasen ympyräradalla: $|q|vB=m\dfrac{v^2}{r}$. Kierrosaika on radan pituus $2\pi r$ jaettuna vauhdilla, ja säde ja vauhti supistuvat pois.
- Ratkaisu 3: **Kaava.** $T=\dfrac{2\pi r}{v}$ ja $r=\dfrac{mv}{|q|B}\;\Rightarrow\; T=\dfrac{2\pi m}{|q|B}$
- Ratkaisu 4: **Muunnokset.** $1\,\text{ns}=10^{-9}\,\text{s}$. Tulos muunnetaan nanosekunneiksi.
- Ratkaisu 5: **Sijoitus.** $T=\dfrac{2\pi\cdot{{m}}\,\text{kg}}{ {{q}}\,\text{C}\cdot{{B}}\,\text{T}}$
- Ratkaisu 6: **Vastaus.** $T={{a}}\,\text{ns}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Kierrosaika ei riipu vauhdista: nopeampi hiukkanen kulkee isompaa ympyrää samassa ajassa. Tämä pätee, kun vauhti on paljon pienempi kuin valon nopeus.
- Virhepalaute aika-ei-2pi (`m / (q * B) * 1000000000`): Kierroksen pituus on $2\pi r$, joten kaavassa tarvitaan $2\pi$.
- Virhepalaute aika-pi (`3.14159265358979 * m / (q * B) * 1000000000`): Radan pituus on $2\pi r$, ei $\pi r$.

**English** (Period in a magnetic field)

- Tilanne (protoni): A proton circles in a magnetic field of flux density ${{B}}\,\text{T}$. Its velocity is perpendicular to the field. Its mass is $1.673\cdot10^{-27}\,\text{kg}$ and the magnitude of its charge $1.602\cdot10^{-19}\,\text{C}$.
- Tilanne (elektroni): An electron circles in a magnetic field of flux density ${{B}}\,\text{T}$. Its velocity is perpendicular to the field. Its mass is $9.109\cdot10^{-31}\,\text{kg}$ and the magnitude of its charge $1.602\cdot10^{-19}\,\text{C}$.
- Tilanne (alfa): An alpha particle circles in a magnetic field of flux density ${{B}}\,\text{T}$. Its velocity is perpendicular to the field. Its mass is $6.645\cdot10^{-27}\,\text{kg}$ and the magnitude of its charge $3.204\cdot10^{-19}\,\text{C}$.
- Kysymys: How long does one revolution take? Answer in $\text{ns}$.
- Ratkaisu 1: **Given and asked.** Given: $B={{B}}\,\text{T}$, $m={{m}}\,\text{kg}$, $|q|={{q}}\,\text{C}$. Asked: the period $T$.
- Ratkaisu 2: **Principle.** The magnetic force keeps the particle on a circle: $|q|vB=m\dfrac{v^2}{r}$. The period is the length $2\pi r$ of the path divided by the speed, and the radius and the speed cancel.
- Ratkaisu 3: **Formula.** $T=\dfrac{2\pi r}{v}$ and $r=\dfrac{mv}{|q|B}\;\Rightarrow\; T=\dfrac{2\pi m}{|q|B}$
- Ratkaisu 4: **Conversions.** $1\,\text{ns}=10^{-9}\,\text{s}$. The result is converted to nanoseconds.
- Ratkaisu 5: **Substitution.** $T=\dfrac{2\pi\cdot{{m}}\,\text{kg}}{ {{q}}\,\text{C}\cdot{{B}}\,\text{T}}$
- Ratkaisu 6: **Answer.** $T={{a}}\,\text{ns}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The period does not depend on the speed: a faster particle moves on a larger circle in the same time. This holds when the speed is much smaller than the speed of light.
- Virhepalaute aika-ei-2pi (`m / (q * B) * 1000000000`): The length of one revolution is $2\pi r$, so the formula needs $2\pi$.
- Virhepalaute aika-pi (`3.14159265358979 * m / (q * B) * 1000000000`): The length of the path is $2\pi r$, not $\pi r$.

**Selkosuomi** (Kierrosaika magneettikentässä)

- Tilanne (protoni): Protoni kiertää ympyrää magneettikentässä. Magneettivuon tiheys on ${{B}}\,\text{T}$. Nopeus on kohtisuorassa kenttää vastaan. Massa on $1{,}673\cdot10^{-27}\,\text{kg}$. Varauksen suuruus on $1{,}602\cdot10^{-19}\,\text{C}$.
- Tilanne (elektroni): Elektroni kiertää ympyrää magneettikentässä. Magneettivuon tiheys on ${{B}}\,\text{T}$. Nopeus on kohtisuorassa kenttää vastaan. Massa on $9{,}109\cdot10^{-31}\,\text{kg}$. Varauksen suuruus on $1{,}602\cdot10^{-19}\,\text{C}$.
- Tilanne (alfa): Alfahiukkanen kiertää ympyrää magneettikentässä. Magneettivuon tiheys on ${{B}}\,\text{T}$. Nopeus on kohtisuorassa kenttää vastaan. Massa on $6{,}645\cdot10^{-27}\,\text{kg}$. Varauksen suuruus on $3{,}204\cdot10^{-19}\,\text{C}$.
- Kysymys: Kuinka kauan yksi kierros kestää? Vastaa yksikössä $\text{ns}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $B={{B}}\,\text{T}$, $m={{m}}\,\text{kg}$, $|q|={{q}}\,\text{C}$. Kysytty: kierrosaika $T$.
- Ratkaisu 2: **Periaate.** Magneettinen voima pitää hiukkasen ympyräradalla: $|q|vB=m\dfrac{v^2}{r}$. Kierrosaika on yhteen kierrokseen kuluva aika. Se on radan pituus $2\pi r$ jaettuna vauhdilla. Säde ja vauhti supistuvat pois.
- Ratkaisu 3: **Kaava.** $T=\dfrac{2\pi r}{v}$ ja $r=\dfrac{mv}{|q|B}\;\Rightarrow\; T=\dfrac{2\pi m}{|q|B}$
- Ratkaisu 4: **Muunnokset.** $1\,\text{ns}=10^{-9}\,\text{s}$. Tulos muunnetaan nanosekunneiksi.
- Ratkaisu 5: **Laskeminen.** $T=\dfrac{2\pi\cdot{{m}}\,\text{kg}}{ {{q}}\,\text{C}\cdot{{B}}\,\text{T}}$
- Ratkaisu 6: **Vastaus.** $T={{a}}\,\text{ns}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Kierrosaika ei riipu vauhdista. Nopeampi hiukkanen kiertää isompaa ympyrää samassa ajassa. Näin on, kun vauhti on paljon pienempi kuin valon nopeus.
- Virhepalaute aika-ei-2pi (`m / (q * B) * 1000000000`): Yhden kierroksen pituus on $2\pi r$. Siksi kaavassa tarvitaan $2\pi$.
- Virhepalaute aika-pi (`3.14159265358979 * m / (q * B) * 1000000000`): Radan pituus on $2\pi r$, ei $\pi r$.

### taajuus

**Esimerkki:** Protoni kiertää ympyrärataa magneettikentässä, jonka vuon tiheys on $0{,}422\,\text{T}$. Sen nopeus on kohtisuorassa kenttää vastaan. Hiukkasen massa on $1{,}673\cdot10^{-27}\,\text{kg}$ ja varauksen suuruus $1{,}602\cdot10^{-19}\,\text{C}$. Mikä on hiukkasen kiertotaajuus? Vastaa yksikössä $\text{MHz}$.

**Vastaus:** 6,43 (yksikkö: MHz)

**Suomi** (Kierrosaika magneettikentässä)

- Tilanne (protoni): Protoni kiertää ympyrärataa magneettikentässä, jonka vuon tiheys on ${{B}}\,\text{T}$. Sen nopeus on kohtisuorassa kenttää vastaan. Hiukkasen massa on $1{,}673\cdot10^{-27}\,\text{kg}$ ja varauksen suuruus $1{,}602\cdot10^{-19}\,\text{C}$.
- Tilanne (elektroni): Elektroni kiertää ympyrärataa magneettikentässä, jonka vuon tiheys on ${{B}}\,\text{T}$. Sen nopeus on kohtisuorassa kenttää vastaan. Hiukkasen massa on $9{,}109\cdot10^{-31}\,\text{kg}$ ja varauksen suuruus $1{,}602\cdot10^{-19}\,\text{C}$.
- Tilanne (alfa): Alfahiukkanen kiertää ympyrärataa magneettikentässä, jonka vuon tiheys on ${{B}}\,\text{T}$. Sen nopeus on kohtisuorassa kenttää vastaan. Hiukkasen massa on $6{,}645\cdot10^{-27}\,\text{kg}$ ja varauksen suuruus $3{,}204\cdot10^{-19}\,\text{C}$.
- Kysymys: Mikä on hiukkasen kiertotaajuus? Vastaa yksikössä $\text{MHz}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $B={{B}}\,\text{T}$, $m={{m}}\,\text{kg}$, $|q|={{q}}\,\text{C}$. Kysytty: kiertotaajuus $f$ eli kierrosten määrä sekunnissa.
- Ratkaisu 2: **Periaate.** Magneettinen voima pitää hiukkasen ympyräradalla: $|q|vB=m\dfrac{v^2}{r}$. Kierrosaika on radan pituus $2\pi r$ jaettuna vauhdilla, ja säde ja vauhti supistuvat pois.
- Ratkaisu 3: **Kaava.** $f=\dfrac1T$ ja $T=\dfrac{2\pi m}{|q|B}\;\Rightarrow\; f=\dfrac{|q|B}{2\pi m}$
- Ratkaisu 4: **Muunnokset.** $1\,\text{MHz}=10^{6}\,\text{Hz}$. Tulos muunnetaan megahertseiksi.
- Ratkaisu 5: **Sijoitus.** $f=\dfrac{ {{q}}\,\text{C}\cdot{{B}}\,\text{T}}{2\pi\cdot{{m}}\,\text{kg}}$
- Ratkaisu 6: **Vastaus.** $f={{a}}\,\text{MHz}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Taajuus ei riipu vauhdista. Tätä käytetään syklotronissa, jossa kiihdytysjännite vaihtaa suuntaa vakiotaajuudella. Tämä pätee, kun vauhti on paljon pienempi kuin valon nopeus.
- Virhepalaute taajuus-ei-2pi (`q * B / m / 1000000`): Taajuudessa jaetaan luvulla $2\pi m$: $2\pi$ kuuluu kierroksen pituuteen.
- Virhepalaute taajuus-pi (`q * B / (3.14159265358979 * m) / 1000000`): Radan pituus on $2\pi r$, ei $\pi r$.

**English** (Period in a magnetic field)

- Tilanne (protoni): A proton circles in a magnetic field of flux density ${{B}}\,\text{T}$. Its velocity is perpendicular to the field. Its mass is $1.673\cdot10^{-27}\,\text{kg}$ and the magnitude of its charge $1.602\cdot10^{-19}\,\text{C}$.
- Tilanne (elektroni): An electron circles in a magnetic field of flux density ${{B}}\,\text{T}$. Its velocity is perpendicular to the field. Its mass is $9.109\cdot10^{-31}\,\text{kg}$ and the magnitude of its charge $1.602\cdot10^{-19}\,\text{C}$.
- Tilanne (alfa): An alpha particle circles in a magnetic field of flux density ${{B}}\,\text{T}$. Its velocity is perpendicular to the field. Its mass is $6.645\cdot10^{-27}\,\text{kg}$ and the magnitude of its charge $3.204\cdot10^{-19}\,\text{C}$.
- Kysymys: What is the frequency of revolution? Answer in $\text{MHz}$.
- Ratkaisu 1: **Given and asked.** Given: $B={{B}}\,\text{T}$, $m={{m}}\,\text{kg}$, $|q|={{q}}\,\text{C}$. Asked: the frequency $f$, the number of revolutions per second.
- Ratkaisu 2: **Principle.** The magnetic force keeps the particle on a circle: $|q|vB=m\dfrac{v^2}{r}$. The period is the length $2\pi r$ of the path divided by the speed, and the radius and the speed cancel.
- Ratkaisu 3: **Formula.** $f=\dfrac1T$ and $T=\dfrac{2\pi m}{|q|B}\;\Rightarrow\; f=\dfrac{|q|B}{2\pi m}$
- Ratkaisu 4: **Conversions.** $1\,\text{MHz}=10^{6}\,\text{Hz}$. The result is converted to megahertz.
- Ratkaisu 5: **Substitution.** $f=\dfrac{ {{q}}\,\text{C}\cdot{{B}}\,\text{T}}{2\pi\cdot{{m}}\,\text{kg}}$
- Ratkaisu 6: **Answer.** $f={{a}}\,\text{MHz}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The frequency does not depend on the speed. The cyclotron uses this: its accelerating voltage changes direction at a constant frequency. This holds when the speed is much smaller than the speed of light.
- Virhepalaute taajuus-ei-2pi (`q * B / m / 1000000`): The frequency is divided by $2\pi m$: the $2\pi$ comes from the length of one revolution.
- Virhepalaute taajuus-pi (`q * B / (3.14159265358979 * m) / 1000000`): The length of the path is $2\pi r$, not $\pi r$.

**Selkosuomi** (Kierrosaika magneettikentässä)

- Tilanne (protoni): Protoni kiertää ympyrää magneettikentässä. Magneettivuon tiheys on ${{B}}\,\text{T}$. Nopeus on kohtisuorassa kenttää vastaan. Massa on $1{,}673\cdot10^{-27}\,\text{kg}$. Varauksen suuruus on $1{,}602\cdot10^{-19}\,\text{C}$.
- Tilanne (elektroni): Elektroni kiertää ympyrää magneettikentässä. Magneettivuon tiheys on ${{B}}\,\text{T}$. Nopeus on kohtisuorassa kenttää vastaan. Massa on $9{,}109\cdot10^{-31}\,\text{kg}$. Varauksen suuruus on $1{,}602\cdot10^{-19}\,\text{C}$.
- Tilanne (alfa): Alfahiukkanen kiertää ympyrää magneettikentässä. Magneettivuon tiheys on ${{B}}\,\text{T}$. Nopeus on kohtisuorassa kenttää vastaan. Massa on $6{,}645\cdot10^{-27}\,\text{kg}$. Varauksen suuruus on $3{,}204\cdot10^{-19}\,\text{C}$.
- Kysymys: Kuinka monta kierrosta hiukkanen tekee sekunnissa (taajuus)? Vastaa yksikössä $\text{MHz}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $B={{B}}\,\text{T}$, $m={{m}}\,\text{kg}$, $|q|={{q}}\,\text{C}$. Kysytty: kiertotaajuus $f$ eli kierrosten määrä sekunnissa.
- Ratkaisu 2: **Periaate.** Magneettinen voima pitää hiukkasen ympyräradalla: $|q|vB=m\dfrac{v^2}{r}$. Kierrosaika on yhteen kierrokseen kuluva aika. Se on radan pituus $2\pi r$ jaettuna vauhdilla. Säde ja vauhti supistuvat pois.
- Ratkaisu 3: **Kaava.** $f=\dfrac1T$ ja $T=\dfrac{2\pi m}{|q|B}\;\Rightarrow\; f=\dfrac{|q|B}{2\pi m}$
- Ratkaisu 4: **Muunnokset.** $1\,\text{MHz}=10^{6}\,\text{Hz}$. Tulos muunnetaan megahertseiksi.
- Ratkaisu 5: **Laskeminen.** $f=\dfrac{ {{q}}\,\text{C}\cdot{{B}}\,\text{T}}{2\pi\cdot{{m}}\,\text{kg}}$
- Ratkaisu 6: **Vastaus.** $f={{a}}\,\text{MHz}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Taajuus ei riipu vauhdista. Syklotroni (hiukkaskiihdytin) käyttää tätä: sen jännite vaihtaa suuntaa aina samalla taajuudella. Näin on, kun vauhti on paljon pienempi kuin valon nopeus.
- Virhepalaute taajuus-ei-2pi (`q * B / m / 1000000`): Taajuudessa jaetaan luvulla $2\pi m$. Luku $2\pi$ tulee kierroksen pituudesta.
- Virhepalaute taajuus-pi (`q * B / (3.14159265358979 * m) / 1000000`): Radan pituus on $2\pi r$, ei $\pi r$.

## 15. Magneettivuo (fy7-5, `fy7-r-magneettivuo`)

### vuo

![vuo](../../../assets/pics/fy7/fy7-5-flux.webp)

**Esimerkki:** Johdinsilmukan pinta-ala on $53{,}4\,\text{cm}^2$, ja se on tasaisessa magneettikentässä, jonka vuon tiheys on $0{,}742\,\text{T}$. Kenttä on kulmassa $62{,}4^\circ$ silmukan tason normaaliin nähden. Kuinka suuri magneettivuo kulkee silmukan läpi? Vastaa yksikössä $\text{mWb}$.

**Vastaus:** 1,84 (yksikkö: mWb)

**Suomi** (Magneettivuo)

- Tilanne (*): Johdinsilmukan pinta-ala on ${{A}}\,\text{cm}^2$, ja se on tasaisessa magneettikentässä, jonka vuon tiheys on ${{B}}\,\text{T}$. Kenttä on kulmassa ${{al}}^\circ$ silmukan tason normaaliin nähden.
- Kysymys: Kuinka suuri magneettivuo kulkee silmukan läpi? Vastaa yksikössä $\text{mWb}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $B={{B}}\,\text{T}$, $A={{A}}\,\text{cm}^2$, $\alpha={{al}}^\circ$. Kysytty: magneettivuo $\Phi$.
- Ratkaisu 2: **Periaate.** Vuo lasketaan silmukan läpi kulkevista kenttäviivoista. Vain kentän osa, joka on kohtisuorassa silmukan tasoa vastaan, menee silmukan läpi.
- Ratkaisu 3: **Kaava.** $\Phi=BA\cos\alpha$
- Ratkaisu 4: **Muunnokset.** $1\,\text{cm}^2=10^{-4}\,\text{m}^2$ ja $1\,\text{mWb}=10^{-3}\,\text{Wb}$.
- Ratkaisu 5: **Sijoitus.** $\Phi={{B}}\,\text{T}\cdot{{A}}\cdot10^{-4}\,\text{m}^2\cdot\cos {{al}}^\circ$
- Ratkaisu 6: **Vastaus.** $\Phi={{a}}\,\text{mWb}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Vuo on pienempi kuin $BA$, koska silmukka on vinossa kentän suhteen.
- Virhepalaute vuo-ei-cos (`B * A / 10`): Silmukka on vinossa: kerro vielä $\cos\alpha$:lla, missä kulma mitataan normaaliin nähden.
- Virhepalaute vuo-sin (`B * A / 10 * sin(al)`): Kulma on kentän ja silmukan normaalin välinen, joten kaavassa on $\cos\alpha$.
- Virhepalaute vuo-cm2 (`B * A * cos(al) * 1000`): Muunna pinta-ala neliömetreiksi ennen sijoitusta.
- Kuvan vaihtoteksti: Kolme kuvaa rinnakkain: vaakasuorat kenttäviivat osoittavat oikealle, ja niiden kohdalla on silmukka. Ensimmäisessä silmukka on pystyssä kenttää vastaan kohtisuorassa, toisessa vinossa ja kolmannessa vaakasuorassa kentän suuntaisena.

**English** (Magnetic flux)

- Tilanne (*): A loop of wire with area ${{A}}\,\text{cm}^2$ is in a uniform magnetic field of flux density ${{B}}\,\text{T}$. The field makes an angle of ${{al}}^\circ$ with the normal of the loop's plane.
- Kysymys: How large is the magnetic flux through the loop? Answer in $\text{mWb}$.
- Ratkaisu 1: **Given and asked.** Given: $B={{B}}\,\text{T}$, $A={{A}}\,\text{cm}^2$, $\alpha={{al}}^\circ$. Asked: the magnetic flux $\Phi$.
- Ratkaisu 2: **Principle.** The flux counts the field lines that pass through the loop. Only the component of the field perpendicular to the loop's plane goes through it.
- Ratkaisu 3: **Formula.** $\Phi=BA\cos\alpha$
- Ratkaisu 4: **Conversions.** $1\,\text{cm}^2=10^{-4}\,\text{m}^2$ and $1\,\text{mWb}=10^{-3}\,\text{Wb}$.
- Ratkaisu 5: **Substitution.** $\Phi={{B}}\,\text{T}\cdot{{A}}\cdot10^{-4}\,\text{m}^2\cdot\cos {{al}}^\circ$
- Ratkaisu 6: **Answer.** $\Phi={{a}}\,\text{mWb}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The flux is smaller than $BA$ because the loop is tilted in the field.
- Virhepalaute vuo-ei-cos (`B * A / 10`): The loop is tilted: multiply by $\cos\alpha$, where the angle is measured from the normal.
- Virhepalaute vuo-sin (`B * A / 10 * sin(al)`): The angle is between the field and the normal of the loop, so the formula has $\cos\alpha$.
- Virhepalaute vuo-cm2 (`B * A * cos(al) * 1000`): Convert the area to square metres before substituting.
- Kuvan vaihtoteksti: Three pictures side by side: horizontal field lines point to the right, with a loop among them. In the first the loop stands upright across the field, in the second it is tilted and in the third it lies flat along the field.

**Selkosuomi** (Magneettivuo)

- Tilanne (*): Johdinsilmukan pinta-ala on ${{A}}\,\text{cm}^2$. Silmukka on tasaisessa magneettikentässä. Magneettivuon tiheys on ${{B}}\,\text{T}$. Kentän ja silmukan normaalin välinen kulma on ${{al}}^\circ$. Normaali on viiva, joka on kohtisuorassa silmukan tasoa vastaan.
- Kysymys: Kuinka suuri magneettivuo kulkee silmukan läpi? Vastaa yksikössä $\text{mWb}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $B={{B}}\,\text{T}$, $A={{A}}\,\text{cm}^2$, $\alpha={{al}}^\circ$. Kysytty: magneettivuo $\Phi$.
- Ratkaisu 2: **Periaate.** Magneettivuo kertoo, kuinka paljon kenttää menee silmukan läpi. Vain se kentän osa, joka on kohtisuorassa silmukan tasoa vastaan, menee läpi.
- Ratkaisu 3: **Kaava.** $\Phi=BA\cos\alpha$
- Ratkaisu 4: **Muunnokset.** $1\,\text{cm}^2=10^{-4}\,\text{m}^2$ ja $1\,\text{mWb}=10^{-3}\,\text{Wb}$.
- Ratkaisu 5: **Laskeminen.** $\Phi={{B}}\,\text{T}\cdot{{A}}\cdot10^{-4}\,\text{m}^2\cdot\cos {{al}}^\circ$
- Ratkaisu 6: **Vastaus.** $\Phi={{a}}\,\text{mWb}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Vuo on pienempi kuin $BA$, koska silmukka on vinossa.
- Virhepalaute vuo-ei-cos (`B * A / 10`): Silmukka on vinossa. Kerro vielä $\cos\alpha$:lla. Kulma mitataan normaalista.
- Virhepalaute vuo-sin (`B * A / 10 * sin(al)`): Kulma on kentän ja normaalin välinen. Siksi kaavassa on $\cos\alpha$.
- Virhepalaute vuo-cm2 (`B * A * cos(al) * 1000`): Muunna pinta-ala neliömetreiksi ennen sijoitusta.
- Kuvan vaihtoteksti: Kolme kuvaa vierekkäin. Kenttäviivat osoittavat oikealle. Ensimmäisessä silmukka on pystyssä, toisessa vinossa ja kolmannessa vaakasuorassa kentän suuntaisena.

### kentta

![kentta](../../../assets/pics/fy7/fy7-5-flux.webp)

**Esimerkki:** Johdinsilmukan pinta-ala on $438\,\text{cm}^2$, ja magneettivuo sen läpi on $7{,}23\,\text{mWb}$ tasaisessa magneettikentässä. Kenttä on kulmassa $24{,}4^\circ$ silmukan tason normaaliin nähden. Kuinka suuri on magneettivuon tiheys?

**Vastaus:** 0,181 (yksikkö: T)

**Suomi** (Magneettivuo)

- Tilanne (*): Johdinsilmukan pinta-ala on ${{A}}\,\text{cm}^2$, ja magneettivuo sen läpi on ${{P}}\,\text{mWb}$ tasaisessa magneettikentässä. Kenttä on kulmassa ${{al}}^\circ$ silmukan tason normaaliin nähden.
- Kysymys: Kuinka suuri on magneettivuon tiheys?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $\Phi={{P}}\,\text{mWb}$, $A={{A}}\,\text{cm}^2$, $\alpha={{al}}^\circ$. Kysytty: magneettivuon tiheys $B$.
- Ratkaisu 2: **Periaate.** Vuo lasketaan silmukan läpi kulkevista kenttäviivoista. Vain kentän osa, joka on kohtisuorassa silmukan tasoa vastaan, menee silmukan läpi.
- Ratkaisu 3: **Kaava.** $\Phi=BA\cos\alpha\;\Rightarrow\; B=\dfrac{\Phi}{A\cos\alpha}$
- Ratkaisu 4: **Muunnokset.** $1\,\text{cm}^2=10^{-4}\,\text{m}^2$ ja $1\,\text{mWb}=10^{-3}\,\text{Wb}$.
- Ratkaisu 5: **Sijoitus.** $B=\dfrac{ {{P}}\cdot10^{-3}\,\text{Wb}}{ {{A}}\cdot10^{-4}\,\text{m}^2\cdot\cos {{al}}^\circ}$
- Ratkaisu 6: **Vastaus.** $B={{a}}\,\text{T}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Kenttä on suurempi kuin $\Phi:A$, koska silmukka on vinossa ja vain osa kentästä menee läpi.
- Virhepalaute kentta-ei-cos (`P * 10 / A`): Vain osa kentästä menee silmukan läpi: jaa myös $\cos\alpha$:lla.
- Virhepalaute kentta-sin (`P * 10 / (A * sin(al))`): Kulma mitataan normaaliin nähden, joten kaavassa on $\cos\alpha$.
- Kuvan vaihtoteksti: Kolme kuvaa rinnakkain: vaakasuorat kenttäviivat osoittavat oikealle, ja niiden kohdalla on silmukka. Ensimmäisessä silmukka on pystyssä kenttää vastaan kohtisuorassa, toisessa vinossa ja kolmannessa vaakasuorassa kentän suuntaisena.

**English** (Magnetic flux)

- Tilanne (*): The magnetic flux through a loop of area ${{A}}\,\text{cm}^2$ is ${{P}}\,\text{mWb}$ in a uniform magnetic field. The field makes an angle of ${{al}}^\circ$ with the normal of the loop's plane.
- Kysymys: How large is the magnetic flux density?
- Ratkaisu 1: **Given and asked.** Given: $\Phi={{P}}\,\text{mWb}$, $A={{A}}\,\text{cm}^2$, $\alpha={{al}}^\circ$. Asked: the flux density $B$.
- Ratkaisu 2: **Principle.** The flux counts the field lines that pass through the loop. Only the component of the field perpendicular to the loop's plane goes through it.
- Ratkaisu 3: **Formula.** $\Phi=BA\cos\alpha\;\Rightarrow\; B=\dfrac{\Phi}{A\cos\alpha}$
- Ratkaisu 4: **Conversions.** $1\,\text{cm}^2=10^{-4}\,\text{m}^2$ and $1\,\text{mWb}=10^{-3}\,\text{Wb}$.
- Ratkaisu 5: **Substitution.** $B=\dfrac{ {{P}}\cdot10^{-3}\,\text{Wb}}{ {{A}}\cdot10^{-4}\,\text{m}^2\cdot\cos {{al}}^\circ}$
- Ratkaisu 6: **Answer.** $B={{a}}\,\text{T}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The field is larger than $\Phi:A$ because the loop is tilted and only part of the field goes through it.
- Virhepalaute kentta-ei-cos (`P * 10 / A`): Only part of the field goes through the loop: divide by $\cos\alpha$ as well.
- Virhepalaute kentta-sin (`P * 10 / (A * sin(al))`): The angle is measured from the normal, so the formula has $\cos\alpha$.
- Kuvan vaihtoteksti: Three pictures side by side: horizontal field lines point to the right, with a loop among them. In the first the loop stands upright across the field, in the second it is tilted and in the third it lies flat along the field.

**Selkosuomi** (Magneettivuo)

- Tilanne (*): Silmukan pinta-ala on ${{A}}\,\text{cm}^2$. Silmukka on tasaisessa magneettikentässä. Magneettivuo silmukan läpi on ${{P}}\,\text{mWb}$. Kentän ja silmukan normaalin välinen kulma on ${{al}}^\circ$. Normaali on viiva, joka on kohtisuorassa silmukan tasoa vastaan.
- Kysymys: Kuinka suuri on magneettivuon tiheys?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $\Phi={{P}}\,\text{mWb}$, $A={{A}}\,\text{cm}^2$, $\alpha={{al}}^\circ$. Kysytty: magneettivuon tiheys $B$.
- Ratkaisu 2: **Periaate.** Magneettivuo kertoo, kuinka paljon kenttää menee silmukan läpi. Vain se kentän osa, joka on kohtisuorassa silmukan tasoa vastaan, menee läpi.
- Ratkaisu 3: **Kaava.** $\Phi=BA\cos\alpha\;\Rightarrow\; B=\dfrac{\Phi}{A\cos\alpha}$
- Ratkaisu 4: **Muunnokset.** $1\,\text{cm}^2=10^{-4}\,\text{m}^2$ ja $1\,\text{mWb}=10^{-3}\,\text{Wb}$.
- Ratkaisu 5: **Laskeminen.** $B=\dfrac{ {{P}}\cdot10^{-3}\,\text{Wb}}{ {{A}}\cdot10^{-4}\,\text{m}^2\cdot\cos {{al}}^\circ}$
- Ratkaisu 6: **Vastaus.** $B={{a}}\,\text{T}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Kenttä on suurempi kuin $\Phi:A$, koska vain osa kentästä menee silmukan läpi.
- Virhepalaute kentta-ei-cos (`P * 10 / A`): Vain osa kentästä menee silmukan läpi. Jaa myös $\cos\alpha$:lla.
- Virhepalaute kentta-sin (`P * 10 / (A * sin(al))`): Kulma mitataan normaalista. Siksi kaavassa on $\cos\alpha$.
- Kuvan vaihtoteksti: Kolme kuvaa vierekkäin. Kenttäviivat osoittavat oikealle. Ensimmäisessä silmukka on pystyssä, toisessa vinossa ja kolmannessa vaakasuorassa kentän suuntaisena.

### kulma

![kulma](../../../assets/pics/fy7/fy7-5-flux.webp)

**Esimerkki:** Johdinsilmukan pinta-ala on $84{,}2\,\text{cm}^2$, ja magneettivuo sen läpi on $1{,}48\,\text{mWb}$ tasaisessa magneettikentässä, jonka vuon tiheys on $0{,}284\,\text{T}$. Kuinka suuri on kentän ja silmukan normaalin välinen kulma? Vastaa asteina.

**Vastaus:** 51,8 (yksikkö: °)

**Suomi** (Magneettivuo)

- Tilanne (*): Johdinsilmukan pinta-ala on ${{A}}\,\text{cm}^2$, ja magneettivuo sen läpi on ${{P}}\,\text{mWb}$ tasaisessa magneettikentässä, jonka vuon tiheys on ${{B}}\,\text{T}$.
- Kysymys: Kuinka suuri on kentän ja silmukan normaalin välinen kulma? Vastaa asteina.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $\Phi={{P}}\,\text{mWb}$, $B={{B}}\,\text{T}$, $A={{A}}\,\text{cm}^2$. Kysytty: kulma $\alpha$.
- Ratkaisu 2: **Periaate.** Vuo lasketaan silmukan läpi kulkevista kenttäviivoista. Vain kentän osa, joka on kohtisuorassa silmukan tasoa vastaan, menee silmukan läpi.
- Ratkaisu 3: **Kaava.** $\Phi=BA\cos\alpha\;\Rightarrow\;\cos\alpha=\dfrac{\Phi}{BA}$
- Ratkaisu 4: **Muunnokset.** $1\,\text{cm}^2=10^{-4}\,\text{m}^2$ ja $1\,\text{mWb}=10^{-3}\,\text{Wb}$.
- Ratkaisu 5: **Sijoitus.** $\cos\alpha=\dfrac{ {{P}}\cdot10^{-3}\,\text{Wb}}{ {{B}}\,\text{T}\cdot{{A}}\cdot10^{-4}\,\text{m}^2}$
- Ratkaisu 6: **Vastaus.** $\alpha={{a}}^\circ$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Vuo on pienempi kuin $BA$, joten kulma on suurempi kuin $0^\circ$.
- Virhepalaute kulma-sin (`arcsin(P * 10 / (B * A))`): Vuon kaavassa on normaalin ja kentän välisen kulman kosini, ei sini.
- Kuvan vaihtoteksti: Kolme kuvaa rinnakkain: vaakasuorat kenttäviivat osoittavat oikealle, ja niiden kohdalla on silmukka. Ensimmäisessä silmukka on pystyssä kenttää vastaan kohtisuorassa, toisessa vinossa ja kolmannessa vaakasuorassa kentän suuntaisena.

**English** (Magnetic flux)

- Tilanne (*): The magnetic flux through a loop of area ${{A}}\,\text{cm}^2$ is ${{P}}\,\text{mWb}$ in a uniform magnetic field of flux density ${{B}}\,\text{T}$.
- Kysymys: How large is the angle between the field and the normal of the loop? Answer in degrees.
- Ratkaisu 1: **Given and asked.** Given: $\Phi={{P}}\,\text{mWb}$, $B={{B}}\,\text{T}$, $A={{A}}\,\text{cm}^2$. Asked: the angle $\alpha$.
- Ratkaisu 2: **Principle.** The flux counts the field lines that pass through the loop. Only the component of the field perpendicular to the loop's plane goes through it.
- Ratkaisu 3: **Formula.** $\Phi=BA\cos\alpha\;\Rightarrow\;\cos\alpha=\dfrac{\Phi}{BA}$
- Ratkaisu 4: **Conversions.** $1\,\text{cm}^2=10^{-4}\,\text{m}^2$ and $1\,\text{mWb}=10^{-3}\,\text{Wb}$.
- Ratkaisu 5: **Substitution.** $\cos\alpha=\dfrac{ {{P}}\cdot10^{-3}\,\text{Wb}}{ {{B}}\,\text{T}\cdot{{A}}\cdot10^{-4}\,\text{m}^2}$
- Ratkaisu 6: **Answer.** $\alpha={{a}}^\circ$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The flux is smaller than $BA$, so the angle is larger than $0^\circ$.
- Virhepalaute kulma-sin (`arcsin(P * 10 / (B * A))`): The flux formula has the cosine of the angle between the normal and the field, not the sine.
- Kuvan vaihtoteksti: Three pictures side by side: horizontal field lines point to the right, with a loop among them. In the first the loop stands upright across the field, in the second it is tilted and in the third it lies flat along the field.

**Selkosuomi** (Magneettivuo)

- Tilanne (*): Silmukan pinta-ala on ${{A}}\,\text{cm}^2$. Silmukka on tasaisessa magneettikentässä. Magneettivuo sen läpi on ${{P}}\,\text{mWb}$. Magneettivuon tiheys on ${{B}}\,\text{T}$.
- Kysymys: Kuinka suuri on kentän ja silmukan normaalin välinen kulma? Vastaa asteina.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $\Phi={{P}}\,\text{mWb}$, $B={{B}}\,\text{T}$, $A={{A}}\,\text{cm}^2$. Kysytty: kulma $\alpha$.
- Ratkaisu 2: **Periaate.** Magneettivuo kertoo, kuinka paljon kenttää menee silmukan läpi. Vain se kentän osa, joka on kohtisuorassa silmukan tasoa vastaan, menee läpi.
- Ratkaisu 3: **Kaava.** $\Phi=BA\cos\alpha\;\Rightarrow\;\cos\alpha=\dfrac{\Phi}{BA}$
- Ratkaisu 4: **Muunnokset.** $1\,\text{cm}^2=10^{-4}\,\text{m}^2$ ja $1\,\text{mWb}=10^{-3}\,\text{Wb}$.
- Ratkaisu 5: **Laskeminen.** $\cos\alpha=\dfrac{ {{P}}\cdot10^{-3}\,\text{Wb}}{ {{B}}\,\text{T}\cdot{{A}}\cdot10^{-4}\,\text{m}^2}$
- Ratkaisu 6: **Vastaus.** $\alpha={{a}}^\circ$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Vuo on pienempi kuin $BA$. Siksi kulma on suurempi kuin $0^\circ$.
- Virhepalaute kulma-sin (`arcsin(P * 10 / (B * A))`): Kaavassa on kosini, ei sini.
- Kuvan vaihtoteksti: Kolme kuvaa vierekkäin. Kenttäviivat osoittavat oikealle. Ensimmäisessä silmukka on pystyssä, toisessa vinossa ja kolmannessa vaakasuorassa kentän suuntaisena.

## 16. Rajakulma (fy7-12, `fy7-r-rajakulma`)

### kulma

![kulma](../../../assets/pics/fy7/fy7-12-water.webp)

**Esimerkki:** Valo kulkee läpinäkyvässä aineessa ($n_1=2{,}13$) kohti aineen ja ilman rajapintaa ($n_2=1{,}00$). Kuinka suuri on rajakulma? Vastaa asteina.

**Vastaus:** 28,0 (yksikkö: °)

**Suomi** (Rajakulma)

- Tilanne (ilma): Valo kulkee läpinäkyvässä aineessa ($n_1={{n1}}$) kohti aineen ja ilman rajapintaa ($n_2={{n2}}$).
- Tilanne (kerros): Valo kulkee nesteessä ($n_1={{n1}}$) kohti rajapintaa, jonka toisella puolella on toinen neste ($n_2={{n2}}$).
- Kysymys: Kuinka suuri on rajakulma? Vastaa asteina.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $n_1={{n1}}$, $n_2={{n2}}$. Kysytty: rajakulma $\alpha_\text{r}$.
- Ratkaisu 2: **Periaate.** Rajakulmassa taitekulma on $90^\circ$: taittunut säde kulkee rajapintaa pitkin. Sitä suuremmilla tulokulmilla valo heijastuu kokonaan takaisin.
- Ratkaisu 3: **Kaava.** $n_1\sin\alpha_\text{r}=n_2\sin90^\circ\;\Rightarrow\;\sin\alpha_\text{r}=\dfrac{n_2}{n_1}$
- Ratkaisu 4: **Muunnokset.** Ei tarvita: taitekerroin on yksikötön.
- Ratkaisu 5: **Sijoitus.** $\alpha_\text{r}=\arcsin\dfrac{ {{n2}}}{ {{n1}}}$
- Ratkaisu 6: **Vastaus.** $\alpha_\text{r}={{a}}^\circ$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Rajakulma on olemassa, koska $n_1>n_2$. Mitä pienempi suhde $n_2/n_1$ on, sitä pienempi on rajakulma.
- Virhepalaute kulma-suhde (`n2 / n1`): Suhde $n_2:n_1$ on rajakulman sini, ei kulma. Ota siitä vielä käänteisfunktio $\arcsin$.
- Virhepalaute kulma-tan (`arctan(n2 / n1)`): Rajakulmassa tarvitaan sini: $\sin\alpha_\text{r}=n_2:n_1$. Tangentti kuuluu Brewsterin lakiin.
- Kuvan vaihtoteksti: Sinisen aineen pohjalla on lamppu, josta lähtee kolme sädettä kohti aineen yläpintaa. Jyrkin säde taittuu ylös, keskimmäinen jatkaa pitkin pintaa ja loivin heijastuu kokonaan takaisin alas. Katkoviivat ovat pinnan normaaleja.

**English** (Critical angle)

- Tilanne (ilma): Light travels in a transparent material ($n_1={{n1}}$) towards its boundary with air ($n_2={{n2}}$).
- Tilanne (kerros): Light travels in a liquid ($n_1={{n1}}$) towards its boundary with another liquid ($n_2={{n2}}$).
- Kysymys: How large is the critical angle? Answer in degrees.
- Ratkaisu 1: **Given and asked.** Given: $n_1={{n1}}$, $n_2={{n2}}$. Asked: the critical angle $\alpha_\text{r}$.
- Ratkaisu 2: **Principle.** At the critical angle the angle of refraction is $90^\circ$: the refracted ray runs along the boundary. At larger angles of incidence the light is totally reflected.
- Ratkaisu 3: **Formula.** $n_1\sin\alpha_\text{r}=n_2\sin90^\circ\;\Rightarrow\;\sin\alpha_\text{r}=\dfrac{n_2}{n_1}$
- Ratkaisu 4: **Conversions.** None needed: a refractive index has no unit.
- Ratkaisu 5: **Substitution.** $\alpha_\text{r}=\arcsin\dfrac{ {{n2}}}{ {{n1}}}$
- Ratkaisu 6: **Answer.** $\alpha_\text{r}={{a}}^\circ$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The critical angle exists because $n_1>n_2$. The smaller the ratio $n_2/n_1$, the smaller the critical angle.
- Virhepalaute kulma-suhde (`n2 / n1`): The ratio $n_2:n_1$ is the sine of the critical angle, not the angle. Take the inverse function $\arcsin$ of it.
- Virhepalaute kulma-tan (`arctan(n2 / n1)`): The critical angle needs the sine: $\sin\alpha_\text{r}=n_2:n_1$. The tangent belongs to Brewster's law.
- Kuvan vaihtoteksti: A lamp at the bottom of a blue material sends three rays towards its surface. The steepest ray refracts upwards, the middle one runs along the surface and the flattest is totally reflected back down. The dashed lines are normals of the surface.

**Selkosuomi** (Rajakulma)

- Tilanne (ilma): Valo kulkee läpinäkyvässä aineessa. Aineen taitekerroin on $n_1={{n1}}$. Valo tulee aineen ja ilman rajalle. Ilman taitekerroin on $n_2={{n2}}$.
- Tilanne (kerros): Valo kulkee nesteessä. Nesteen taitekerroin on $n_1={{n1}}$. Valo tulee toisen nesteen rajalle. Toisen nesteen taitekerroin on $n_2={{n2}}$.
- Kysymys: Kuinka suuri on rajakulma? Vastaa asteina.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $n_1={{n1}}$, $n_2={{n2}}$. Kysytty: rajakulma $\alpha_\text{r}$.
- Ratkaisu 2: **Periaate.** Rajakulmassa taittunut säde kulkee pitkin rajapintaa (taitekulma on $90^\circ$). Jos tulokulma on suurempi, koko valo heijastuu takaisin.
- Ratkaisu 3: **Kaava.** $n_1\sin\alpha_\text{r}=n_2\sin90^\circ\;\Rightarrow\;\sin\alpha_\text{r}=\dfrac{n_2}{n_1}$
- Ratkaisu 4: **Muunnokset.** Ei tarvita. Taitekertoimella ei ole yksikköä.
- Ratkaisu 5: **Laskeminen.** $\alpha_\text{r}=\arcsin\dfrac{ {{n2}}}{ {{n1}}}$
- Ratkaisu 6: **Vastaus.** $\alpha_\text{r}={{a}}^\circ$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Rajakulma on olemassa, koska $n_1>n_2$. Kun suhde $n_2/n_1$ on pieni, rajakulma on pieni.
- Virhepalaute kulma-suhde (`n2 / n1`): Luku $n_2:n_1$ on rajakulman sini. Laske kulma funktiolla $\arcsin$.
- Virhepalaute kulma-tan (`arctan(n2 / n1)`): Käytä siniä: $\sin\alpha_\text{r}=n_2:n_1$. Tangentti kuuluu Brewsterin lakiin.
- Kuvan vaihtoteksti: Sinisen aineen pohjalla on lamppu. Siitä lähtee kolme sädettä ylöspäin. Yksi säde taittuu ulos, yksi kulkee pitkin pintaa ja yksi heijastuu takaisin. Katkoviivat ovat pinnan normaaleja.

### kerroin

![kerroin](../../../assets/pics/fy7/fy7-12-water.webp)

**Esimerkki:** Läpinäkyvän aineen ja ilman ($n_2=1{,}00$) rajapinnassa rajakulma on $29{,}6^\circ$. Mikä on aineen taitekerroin?

**Vastaus:** 2,02 (yksikkö: 1)

**Suomi** (Rajakulma)

- Tilanne (*): Läpinäkyvän aineen ja ilman ($n_2=1{,}00$) rajapinnassa rajakulma on ${{al}}^\circ$.
- Kysymys: Mikä on aineen taitekerroin?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $\alpha_\text{r}={{al}}^\circ$, $n_2=1{,}00$. Kysytty: taitekerroin $n_1$.
- Ratkaisu 2: **Periaate.** Rajakulmassa taitekulma on $90^\circ$: taittunut säde kulkee rajapintaa pitkin. Sitä suuremmilla tulokulmilla valo heijastuu kokonaan takaisin.
- Ratkaisu 3: **Kaava.** $n_1\sin\alpha_\text{r}=n_2\sin90^\circ\;\Rightarrow\; n_1=\dfrac{n_2}{\sin\alpha_\text{r}}$
- Ratkaisu 4: **Muunnokset.** Ei tarvita: taitekerroin on yksikötön.
- Ratkaisu 5: **Sijoitus.** $n_1=\dfrac{1{,}00}{\sin {{al}}^\circ}$
- Ratkaisu 6: **Vastaus.** $n_1={{a}}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Taitekerroin on suurempi kuin ilman, joten kokonaisheijastuminen on mahdollista.
- Virhepalaute kerroin-sin (`sin(al)`): Tämä on $\sin\alpha_\text{r}$. Taitekerroin on sen käänteisluku, koska $n_1>1$.
- Virhepalaute kerroin-tan (`1 / tan(al)`): Rajakulman kaavassa on sini, ei tangentti.
- Kuvan vaihtoteksti: Sinisen aineen pohjalla on lamppu, josta lähtee kolme sädettä kohti aineen yläpintaa. Jyrkin säde taittuu ylös, keskimmäinen jatkaa pitkin pintaa ja loivin heijastuu kokonaan takaisin alas. Katkoviivat ovat pinnan normaaleja.

**English** (Critical angle)

- Tilanne (*): At the boundary between a transparent material and air ($n_2=1.00$) the critical angle is ${{al}}^\circ$.
- Kysymys: What is the refractive index of the material?
- Ratkaisu 1: **Given and asked.** Given: $\alpha_\text{r}={{al}}^\circ$, $n_2=1.00$. Asked: the refractive index $n_1$.
- Ratkaisu 2: **Principle.** At the critical angle the angle of refraction is $90^\circ$: the refracted ray runs along the boundary. At larger angles of incidence the light is totally reflected.
- Ratkaisu 3: **Formula.** $n_1\sin\alpha_\text{r}=n_2\sin90^\circ\;\Rightarrow\; n_1=\dfrac{n_2}{\sin\alpha_\text{r}}$
- Ratkaisu 4: **Conversions.** None needed: a refractive index has no unit.
- Ratkaisu 5: **Substitution.** $n_1=\dfrac{1.00}{\sin {{al}}^\circ}$
- Ratkaisu 6: **Answer.** $n_1={{a}}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The index is larger than that of air, so total internal reflection is possible.
- Virhepalaute kerroin-sin (`sin(al)`): This is $\sin\alpha_\text{r}$. The refractive index is its reciprocal, because $n_1>1$.
- Virhepalaute kerroin-tan (`1 / tan(al)`): The formula for the critical angle has the sine, not the tangent.
- Kuvan vaihtoteksti: A lamp at the bottom of a blue material sends three rays towards its surface. The steepest ray refracts upwards, the middle one runs along the surface and the flattest is totally reflected back down. The dashed lines are normals of the surface.

**Selkosuomi** (Rajakulma)

- Tilanne (*): Valo tulee läpinäkyvästä aineesta ilmaan ($n_2=1{,}00$). Rajakulma on ${{al}}^\circ$.
- Kysymys: Mikä on aineen taitekerroin?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $\alpha_\text{r}={{al}}^\circ$, $n_2=1{,}00$. Kysytty: taitekerroin $n_1$.
- Ratkaisu 2: **Periaate.** Rajakulmassa taittunut säde kulkee pitkin rajapintaa (taitekulma on $90^\circ$). Jos tulokulma on suurempi, koko valo heijastuu takaisin.
- Ratkaisu 3: **Kaava.** $n_1\sin\alpha_\text{r}=n_2\sin90^\circ\;\Rightarrow\; n_1=\dfrac{n_2}{\sin\alpha_\text{r}}$
- Ratkaisu 4: **Muunnokset.** Ei tarvita. Taitekertoimella ei ole yksikköä.
- Ratkaisu 5: **Laskeminen.** $n_1=\dfrac{1{,}00}{\sin {{al}}^\circ}$
- Ratkaisu 6: **Vastaus.** $n_1={{a}}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Aineen taitekerroin on suurempi kuin ilman. Siksi koko valo voi heijastua takaisin.
- Virhepalaute kerroin-sin (`sin(al)`): Tämä on $\sin\alpha_\text{r}$. Taitekerroin on sen käänteisluku, koska $n_1>1$.
- Virhepalaute kerroin-tan (`1 / tan(al)`): Rajakulman kaavassa on sini, ei tangentti.
- Kuvan vaihtoteksti: Sinisen aineen pohjalla on lamppu. Siitä lähtee kolme sädettä ylöspäin. Yksi säde taittuu ulos, yksi kulkee pitkin pintaa ja yksi heijastuu takaisin. Katkoviivat ovat pinnan normaaleja.

## 17. Heijastuksenestopinnoite (fy7-14, `fy7-r-kalvo`)

### paksuus

![paksuus](../../../assets/pics/fy7/fy7-rutiini-kalvo.png)

**Esimerkki:** Lasilinssin ($n=1{,}52$) pinnalle tehdään heijastuksenestopinnoite, jonka taitekerroin on $n=1{,}21$. Pinnoite mitoitetaan valolle, jonka aallonpituus ilmassa on $504\,\text{nm}$. Valo tulee kohtisuoraan. Kuinka paksu on ohuin tällainen pinnoite? Vastaa yksikössä $\text{nm}$.

**Vastaus:** 104 (yksikkö: nm)

**Suomi** (Heijastuksenestopinnoite)

- Tilanne (*): Lasilinssin ($n=1{,}52$) pinnalle tehdään heijastuksenestopinnoite, jonka taitekerroin on $n={{n}}$. Pinnoite mitoitetaan valolle, jonka aallonpituus ilmassa on ${{lam}}\,\text{nm}$. Valo tulee kohtisuoraan.
- Kysymys: Kuinka paksu on ohuin tällainen pinnoite? Vastaa yksikössä $\text{nm}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $\lambda={{lam}}\,\text{nm}$, $n={{n}}$. Kysytty: kalvon paksuus $d$.
- Ratkaisu 2: **Periaate.** Kalvon molemmista pinnoista heijastuva valo kääntää vaihettaan puoli aallonpituutta, joten muutokset kumoavat toisensa. Heikentävä ehto on $2nd=(k+\tfrac12)\lambda$, ja ohuimmalle kalvolle $k=0$.
- Ratkaisu 3: **Kaava.** $2nd=\tfrac12\lambda\;\Rightarrow\; d=\dfrac{\lambda}{4n}$
- Ratkaisu 4: **Muunnokset.** Ei tarvita: pituudet ovat nanometreinä, ja tulos on myös nanometreinä.
- Ratkaisu 5: **Sijoitus.** $d=\dfrac{ {{lam}}\,\text{nm}}{4\cdot{{n}}}$
- Ratkaisu 6: **Vastaus.** $d={{a}}\,\text{nm}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Paksuus on noin neljäsosa aallonpituudesta kalvossa, eli noin sata nanometriä.
- Virhepalaute paksuus-puoli (`lam / (2 * n)`): Valo kulkee kalvon läpi kahteen kertaan, joten matkaero on $2nd$. Heikennys vaatii $2nd=\tfrac12\lambda$.
- Virhepalaute paksuus-ei-n (`lam / 4`): Aallonpituus kalvossa on lyhyempi kuin ilmassa: jaa myös taitekertoimella.
- Kuvan vaihtoteksti: Poikkileikkaus: ylinnä ilma, sen alla ohut pinnoite ja alimpana lasi. Valonsäde osuu pinnoitteen yläpintaan, ja osa heijastuu. Loput kulkee pinnoitteeseen. Lasin pinnalla osa heijastuu takaisin ylös ilmaan ja osa jatkaa lasiin. Kaksipäinen nuoli d näyttää pinnoitteen paksuuden. Säteet on piirretty vinoon, jotta ne erottuvat.

**English** (Antireflection coating)

- Tilanne (*): An antireflection coating with refractive index $n={{n}}$ is made on a glass lens ($n=1.52$). The coating is designed for light with a wavelength of ${{lam}}\,\text{nm}$ in air. The light arrives perpendicularly.
- Kysymys: How thick is the thinnest such coating? Answer in $\text{nm}$.
- Ratkaisu 1: **Given and asked.** Given: $\lambda={{lam}}\,\text{nm}$, $n={{n}}$. Asked: the thickness $d$ of the film.
- Ratkaisu 2: **Principle.** The light reflected from both surfaces of the film has its phase reversed, so the two reversals cancel. Destructive interference needs $2nd=(k+\tfrac12)\lambda$, and the thinnest film has $k=0$.
- Ratkaisu 3: **Formula.** $2nd=\tfrac12\lambda\;\Rightarrow\; d=\dfrac{\lambda}{4n}$
- Ratkaisu 4: **Conversions.** None needed: the lengths are in nanometres, and so is the result.
- Ratkaisu 5: **Substitution.** $d=\dfrac{ {{lam}}\,\text{nm}}{4\cdot{{n}}}$
- Ratkaisu 6: **Answer.** $d={{a}}\,\text{nm}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The thickness is about a quarter of the wavelength in the film, roughly one hundred nanometres.
- Virhepalaute paksuus-puoli (`lam / (2 * n)`): The light crosses the film twice, so the path difference is $2nd$. Destructive interference needs $2nd=\tfrac12\lambda$.
- Virhepalaute paksuus-ei-n (`lam / 4`): The wavelength in the film is shorter than in air: divide by the refractive index too.
- Kuvan vaihtoteksti: Cross-section: air at the top, a thin coating below it and glass at the bottom. A ray hits the top of the coating and part of it is reflected. The rest enters the coating. At the glass surface part is reflected back up into the air and part continues into the glass. A double arrow d shows the thickness of the coating. The rays are drawn slanted so that they can be told apart.

**Selkosuomi** (Heijastusta vähentävä kalvo)

- Tilanne (*): Lasilinssin ($n=1{,}52$) pintaan tehdään ohut kalvo, joka vähentää heijastusta. Kalvon taitekerroin on $n={{n}}$. Kalvo tehdään valolle, jonka aallonpituus ilmassa on ${{lam}}\,\text{nm}$. Valo tulee kohtisuoraan.
- Kysymys: Kuinka paksu on ohuin tällainen kalvo? Vastaa yksikössä $\text{nm}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $\lambda={{lam}}\,\text{nm}$, $n={{n}}$. Kysytty: kalvon paksuus $d$.
- Ratkaisu 2: **Periaate.** Kalvon molemmilla pinnoilla heijastuvan aallon vaihe muuttuu puoli aallonpituutta. Muutokset kumoavat toisensa. Heijastus heikkenee, kun $2nd=(k+\tfrac12)\lambda$. Ohuimmalla kalvolla $k=0$.
- Ratkaisu 3: **Kaava.** $2nd=\tfrac12\lambda\;\Rightarrow\; d=\dfrac{\lambda}{4n}$
- Ratkaisu 4: **Muunnokset.** Ei tarvita. Pituudet ovat nanometreinä, ja tulos on myös nanometreinä.
- Ratkaisu 5: **Laskeminen.** $d=\dfrac{ {{lam}}\,\text{nm}}{4\cdot{{n}}}$
- Ratkaisu 6: **Vastaus.** $d={{a}}\,\text{nm}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Paksuus on noin neljäsosa aallonpituudesta kalvossa. Se on noin sata nanometriä.
- Virhepalaute paksuus-puoli (`lam / (2 * n)`): Valo kulkee kalvon läpi kaksi kertaa. Matkaero on $2nd$. Heijastus heikkenee, kun $2nd=\tfrac12\lambda$.
- Virhepalaute paksuus-ei-n (`lam / 4`): Aallonpituus kalvossa on lyhyempi kuin ilmassa. Jaa myös taitekertoimella.
- Kuvan vaihtoteksti: Kuva sivulta. Ylhäällä on ilmaa, keskellä ohut kalvo ja alhaalla lasi. Säde osuu kalvoon, ja osa heijastuu. Loput menee kalvoon. Lasin pinnalla osa heijastuu takaisin ylös ja osa menee lasiin. Nuoli d näyttää kalvon paksuuden. Säteet on piirretty vinoon, jotta ne näkyvät erikseen.

### aallonpituus

![aallonpituus](../../../assets/pics/fy7/fy7-rutiini-kalvo.png)

**Esimerkki:** Lasilinssin ($n=1{,}52$) pinnalla on ohuin mahdollinen heijastuksenestopinnoite: sen taitekerroin on $n=1{,}45$ ja paksuus $107\,\text{nm}$. Valo tulee kohtisuoraan. Mille aallonpituudelle pinnoite on mitoitettu? Vastaa yksikössä $\text{nm}$.

**Vastaus:** 621 (yksikkö: nm)

**Suomi** (Heijastuksenestopinnoite)

- Tilanne (*): Lasilinssin ($n=1{,}52$) pinnalla on ohuin mahdollinen heijastuksenestopinnoite: sen taitekerroin on $n={{n}}$ ja paksuus ${{d}}\,\text{nm}$. Valo tulee kohtisuoraan.
- Kysymys: Mille aallonpituudelle pinnoite on mitoitettu? Vastaa yksikössä $\text{nm}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $d={{d}}\,\text{nm}$, $n={{n}}$. Kysytty: aallonpituus $\lambda$.
- Ratkaisu 2: **Periaate.** Kalvon molemmista pinnoista heijastuva valo kääntää vaihettaan puoli aallonpituutta, joten muutokset kumoavat toisensa. Heikentävä ehto on $2nd=(k+\tfrac12)\lambda$, ja ohuimmalle kalvolle $k=0$.
- Ratkaisu 3: **Kaava.** $2nd=\tfrac12\lambda\;\Rightarrow\;\lambda=4nd$
- Ratkaisu 4: **Muunnokset.** Ei tarvita: pituudet ovat nanometreinä, ja tulos on myös nanometreinä.
- Ratkaisu 5: **Sijoitus.** $\lambda=4\cdot{{n}}\cdot{{d}}\,\text{nm}$
- Ratkaisu 6: **Vastaus.** $\lambda={{a}}\,\text{nm}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Aallonpituus on näkyvän valon alueella, noin $400$–$700\,\text{nm}$.
- Virhepalaute aallonpituus-puoli (`2 * n * d`): Heikentävä ehto on $2nd=\tfrac12\lambda$, joten $\lambda$ on kaksi kertaa $2nd$.
- Virhepalaute aallonpituus-ei-n (`4 * d`): Optinen matkaero sisältää taitekertoimen: $2nd$.
- Kuvan vaihtoteksti: Poikkileikkaus: ylinnä ilma, sen alla ohut pinnoite ja alimpana lasi. Valonsäde osuu pinnoitteen yläpintaan, ja osa heijastuu. Loput kulkee pinnoitteeseen. Lasin pinnalla osa heijastuu takaisin ylös ilmaan ja osa jatkaa lasiin. Kaksipäinen nuoli d näyttää pinnoitteen paksuuden. Säteet on piirretty vinoon, jotta ne erottuvat.

**English** (Antireflection coating)

- Tilanne (*): A glass lens ($n=1.52$) has the thinnest possible antireflection coating, with refractive index $n={{n}}$ and thickness ${{d}}\,\text{nm}$. The light arrives perpendicularly.
- Kysymys: For which wavelength is the coating designed? Answer in $\text{nm}$.
- Ratkaisu 1: **Given and asked.** Given: $d={{d}}\,\text{nm}$, $n={{n}}$. Asked: the wavelength $\lambda$.
- Ratkaisu 2: **Principle.** The light reflected from both surfaces of the film has its phase reversed, so the two reversals cancel. Destructive interference needs $2nd=(k+\tfrac12)\lambda$, and the thinnest film has $k=0$.
- Ratkaisu 3: **Formula.** $2nd=\tfrac12\lambda\;\Rightarrow\;\lambda=4nd$
- Ratkaisu 4: **Conversions.** None needed: the lengths are in nanometres, and so is the result.
- Ratkaisu 5: **Substitution.** $\lambda=4\cdot{{n}}\cdot{{d}}\,\text{nm}$
- Ratkaisu 6: **Answer.** $\lambda={{a}}\,\text{nm}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The wavelength is in the visible range, about $400$–$700\,\text{nm}$.
- Virhepalaute aallonpituus-puoli (`2 * n * d`): Destructive interference needs $2nd=\tfrac12\lambda$, so $\lambda$ is twice $2nd$.
- Virhepalaute aallonpituus-ei-n (`4 * d`): The optical path difference includes the refractive index: $2nd$.
- Kuvan vaihtoteksti: Cross-section: air at the top, a thin coating below it and glass at the bottom. A ray hits the top of the coating and part of it is reflected. The rest enters the coating. At the glass surface part is reflected back up into the air and part continues into the glass. A double arrow d shows the thickness of the coating. The rays are drawn slanted so that they can be told apart.

**Selkosuomi** (Heijastusta vähentävä kalvo)

- Tilanne (*): Lasilinssin ($n=1{,}52$) pinnalla on heijastusta vähentävä kalvo. Se on ohuin mahdollinen. Kalvon taitekerroin on $n={{n}}$ ja paksuus ${{d}}\,\text{nm}$. Valo tulee kohtisuoraan.
- Kysymys: Mille aallonpituudelle kalvo on tehty? Vastaa yksikössä $\text{nm}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $d={{d}}\,\text{nm}$, $n={{n}}$. Kysytty: aallonpituus $\lambda$.
- Ratkaisu 2: **Periaate.** Kalvon molemmilla pinnoilla heijastuvan aallon vaihe muuttuu puoli aallonpituutta. Muutokset kumoavat toisensa. Heijastus heikkenee, kun $2nd=(k+\tfrac12)\lambda$. Ohuimmalla kalvolla $k=0$.
- Ratkaisu 3: **Kaava.** $2nd=\tfrac12\lambda\;\Rightarrow\;\lambda=4nd$
- Ratkaisu 4: **Muunnokset.** Ei tarvita. Pituudet ovat nanometreinä, ja tulos on myös nanometreinä.
- Ratkaisu 5: **Laskeminen.** $\lambda=4\cdot{{n}}\cdot{{d}}\,\text{nm}$
- Ratkaisu 6: **Vastaus.** $\lambda={{a}}\,\text{nm}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Aallonpituus on näkyvää valoa, noin $400$–$700\,\text{nm}$.
- Virhepalaute aallonpituus-puoli (`2 * n * d`): Heikennys vaatii $2nd=\tfrac12\lambda$. Siksi $\lambda$ on kaksi kertaa $2nd$.
- Virhepalaute aallonpituus-ei-n (`4 * d`): Matkaerossa on mukana taitekerroin: $2nd$.
- Kuvan vaihtoteksti: Kuva sivulta. Ylhäällä on ilmaa, keskellä ohut kalvo ja alhaalla lasi. Säde osuu kalvoon, ja osa heijastuu. Loput menee kalvoon. Lasin pinnalla osa heijastuu takaisin ylös ja osa menee lasiin. Nuoli d näyttää kalvon paksuuden. Säteet on piirretty vinoon, jotta ne näkyvät erikseen.

## 18. Brewsterin kulma (fy7-15, `fy7-r-brewster`)

### kulma

![kulma](../../../assets/pics/fy7/fy7-15-brewster.webp)

**Esimerkki:** Valo tulee ilmasta ($n_1=1{,}00$) läpinäkyvän aineen ($n_2=1{,}99$) pintaan. Missä tulokulmassa heijastunut valo on täysin polarisoitunutta? Vastaa asteina.

**Vastaus:** 63,3 (yksikkö: °)

**Suomi** (Brewsterin kulma)

- Tilanne (ilma): Valo tulee ilmasta ($n_1={{n1}}$) läpinäkyvän aineen ($n_2={{n2}}$) pintaan.
- Tilanne (neste): Valo tulee nesteestä ($n_1={{n1}}$) lasin ($n_2={{n2}}$) pintaan.
- Kysymys: Missä tulokulmassa heijastunut valo on täysin polarisoitunutta? Vastaa asteina.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $n_1={{n1}}$, $n_2={{n2}}$. Kysytty: Brewsterin kulma $\alpha_\text{B}$.
- Ratkaisu 2: **Periaate.** Brewsterin kulmassa heijastunut ja taittunut säde ovat kohtisuorassa toisiaan vastaan, ja taittumislaista seuraa Brewsterin laki.
- Ratkaisu 3: **Kaava.** $\tan\alpha_\text{B}=\dfrac{n_2}{n_1}$
- Ratkaisu 4: **Muunnokset.** Ei tarvita: taitekerroin on yksikötön.
- Ratkaisu 5: **Sijoitus.** $\alpha_\text{B}=\arctan\dfrac{ {{n2}}}{ {{n1}}}$
- Ratkaisu 6: **Vastaus.** $\alpha_\text{B}={{a}}^\circ$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Koska $n_2>n_1$, kulma on yli $45^\circ$.
- Virhepalaute kulma-kaanteinen (`arctan(n1 / n2)`): Osamäärä on väärin päin: $\tan\alpha_\text{B}=n_2:n_1$, missä $n_2$ on aine, johon valo taittuu.
- Virhepalaute kulma-rajakulma (`arcsin(n1 / n2)`): Tämä on rajakulman laskutapa. Brewsterin laissa on tangentti.
- Kuvan vaihtoteksti: Valonsäde tulee yläpuolelta sinisen aineen pintaan. Tulevassa säteessä on pisteitä ja kaksoisnuolia, heijastuneessa vain pisteitä ja aineeseen taittuneessa enimmäkseen kaksoisnuolia. Heijastuneen ja taittuneen säteen välissä on suora kulma, ja katkoviiva on pinnan normaali.

**English** (Brewster's angle)

- Tilanne (ilma): Light travels from air ($n_1={{n1}}$) to the surface of a transparent material ($n_2={{n2}}$).
- Tilanne (neste): Light travels from a liquid ($n_1={{n1}}$) to the surface of glass ($n_2={{n2}}$).
- Kysymys: At what angle of incidence is the reflected light completely polarised? Answer in degrees.
- Ratkaisu 1: **Given and asked.** Given: $n_1={{n1}}$, $n_2={{n2}}$. Asked: Brewster's angle $\alpha_\text{B}$.
- Ratkaisu 2: **Principle.** At Brewster's angle the reflected and refracted rays are perpendicular to each other, and the law of refraction gives Brewster's law.
- Ratkaisu 3: **Formula.** $\tan\alpha_\text{B}=\dfrac{n_2}{n_1}$
- Ratkaisu 4: **Conversions.** None needed: a refractive index has no unit.
- Ratkaisu 5: **Substitution.** $\alpha_\text{B}=\arctan\dfrac{ {{n2}}}{ {{n1}}}$
- Ratkaisu 6: **Answer.** $\alpha_\text{B}={{a}}^\circ$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** Because $n_2>n_1$, the angle is over $45^\circ$.
- Virhepalaute kulma-kaanteinen (`arctan(n1 / n2)`): The ratio is upside down: $\tan\alpha_\text{B}=n_2:n_1$, where $n_2$ is the material the light refracts into.
- Virhepalaute kulma-rajakulma (`arcsin(n1 / n2)`): This is how a critical angle is calculated. Brewster's law uses the tangent.
- Kuvan vaihtoteksti: A ray comes from above to the surface of a blue material. The incoming ray has dots and double arrows, the reflected ray only dots and the refracted ray mostly double arrows. There is a right angle between the reflected and refracted rays, and the dashed line is the normal.

**Selkosuomi** (Brewsterin kulma)

- Tilanne (ilma): Valo tulee ilmasta läpinäkyvän aineen pintaan. Ilman taitekerroin on $n_1={{n1}}$. Aineen taitekerroin on $n_2={{n2}}$.
- Tilanne (neste): Valo tulee nesteestä lasin pintaan. Nesteen taitekerroin on $n_1={{n1}}$. Lasin taitekerroin on $n_2={{n2}}$.
- Kysymys: Millä tulokulmalla heijastunut valo on täysin polarisoitunutta? Vastaa asteina.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $n_1={{n1}}$, $n_2={{n2}}$. Kysytty: Brewsterin kulma $\alpha_\text{B}$.
- Ratkaisu 2: **Periaate.** Brewsterin kulmassa heijastunut säde ja taittunut säde ovat kohtisuorassa toisiaan vastaan. Siitä saadaan Brewsterin laki.
- Ratkaisu 3: **Kaava.** $\tan\alpha_\text{B}=\dfrac{n_2}{n_1}$
- Ratkaisu 4: **Muunnokset.** Ei tarvita. Taitekertoimella ei ole yksikköä.
- Ratkaisu 5: **Laskeminen.** $\alpha_\text{B}=\arctan\dfrac{ {{n2}}}{ {{n1}}}$
- Ratkaisu 6: **Vastaus.** $\alpha_\text{B}={{a}}^\circ$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Koska $n_2>n_1$, kulma on yli $45^\circ$.
- Virhepalaute kulma-kaanteinen (`arctan(n1 / n2)`): Osamäärä on väärin päin: $\tan\alpha_\text{B}=n_2:n_1$. $n_2$ on aine, johon valo taittuu.
- Virhepalaute kulma-rajakulma (`arcsin(n1 / n2)`): Näin lasketaan rajakulma. Brewsterin laissa on tangentti.
- Kuvan vaihtoteksti: Säde tulee ylhäältä sinisen aineen pintaan. Tulevassa säteessä on pisteitä ja nuolia. Heijastuneessa säteessä on vain pisteitä. Aineessa kulkevassa säteessä on enimmäkseen nuolia. Näiden kahden säteen välissä on suora kulma. Katkoviiva on pinnan normaali.

### kerroin

![kerroin](../../../assets/pics/fy7/fy7-15-brewster.webp)

**Esimerkki:** Kun valo tulee ilmasta ($n_1=1{,}00$) erään aineen pintaan tulokulmassa $65{,}8^\circ$, heijastunut valo on täysin polarisoitunutta. Mikä on aineen taitekerroin?

**Vastaus:** 2,23 (yksikkö: 1)

**Suomi** (Brewsterin kulma)

- Tilanne (*): Kun valo tulee ilmasta ($n_1=1{,}00$) erään aineen pintaan tulokulmassa ${{al}}^\circ$, heijastunut valo on täysin polarisoitunutta.
- Kysymys: Mikä on aineen taitekerroin?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $\alpha_\text{B}={{al}}^\circ$, $n_1=1{,}00$. Kysytty: taitekerroin $n_2$.
- Ratkaisu 2: **Periaate.** Brewsterin kulmassa heijastunut ja taittunut säde ovat kohtisuorassa toisiaan vastaan, ja taittumislaista seuraa Brewsterin laki.
- Ratkaisu 3: **Kaava.** $\tan\alpha_\text{B}=\dfrac{n_2}{n_1}\;\Rightarrow\; n_2=n_1\tan\alpha_\text{B}$
- Ratkaisu 4: **Muunnokset.** Ei tarvita: taitekerroin on yksikötön.
- Ratkaisu 5: **Sijoitus.** $n_2=1{,}00\cdot\tan {{al}}^\circ$
- Ratkaisu 6: **Vastaus.** $n_2={{a}}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Kulma on yli $45^\circ$, joten aineen taitekerroin on suurempi kuin ilman.
- Virhepalaute kerroin-sin (`sin(al)`): Brewsterin laissa on tangentti, ei sini.
- Virhepalaute kerroin-kaanteinen (`1 / tan(al)`): Osamäärä on väärin päin: $n_2=n_1\tan\alpha_\text{B}$.
- Kuvan vaihtoteksti: Valonsäde tulee yläpuolelta sinisen aineen pintaan. Tulevassa säteessä on pisteitä ja kaksoisnuolia, heijastuneessa vain pisteitä ja aineeseen taittuneessa enimmäkseen kaksoisnuolia. Heijastuneen ja taittuneen säteen välissä on suora kulma, ja katkoviiva on pinnan normaali.

**English** (Brewster's angle)

- Tilanne (*): When light from air ($n_1=1.00$) hits the surface of a material at an angle of incidence of ${{al}}^\circ$, the reflected light is completely polarised.
- Kysymys: What is the refractive index of the material?
- Ratkaisu 1: **Given and asked.** Given: $\alpha_\text{B}={{al}}^\circ$, $n_1=1.00$. Asked: the refractive index $n_2$.
- Ratkaisu 2: **Principle.** At Brewster's angle the reflected and refracted rays are perpendicular to each other, and the law of refraction gives Brewster's law.
- Ratkaisu 3: **Formula.** $\tan\alpha_\text{B}=\dfrac{n_2}{n_1}\;\Rightarrow\; n_2=n_1\tan\alpha_\text{B}$
- Ratkaisu 4: **Conversions.** None needed: a refractive index has no unit.
- Ratkaisu 5: **Substitution.** $n_2=1.00\cdot\tan {{al}}^\circ$
- Ratkaisu 6: **Answer.** $n_2={{a}}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The angle is over $45^\circ$, so the index of the material is larger than that of air.
- Virhepalaute kerroin-sin (`sin(al)`): Brewster's law has the tangent, not the sine.
- Virhepalaute kerroin-kaanteinen (`1 / tan(al)`): The ratio is upside down: $n_2=n_1\tan\alpha_\text{B}$.
- Kuvan vaihtoteksti: A ray comes from above to the surface of a blue material. The incoming ray has dots and double arrows, the reflected ray only dots and the refracted ray mostly double arrows. There is a right angle between the reflected and refracted rays, and the dashed line is the normal.

**Selkosuomi** (Brewsterin kulma)

- Tilanne (*): Valo tulee ilmasta ($n_1=1{,}00$) erään aineen pintaan. Kun tulokulma on ${{al}}^\circ$, heijastunut valo on täysin polarisoitunutta (se värähtelee vain yhteen suuntaan).
- Kysymys: Mikä on aineen taitekerroin?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $\alpha_\text{B}={{al}}^\circ$, $n_1=1{,}00$. Kysytty: taitekerroin $n_2$.
- Ratkaisu 2: **Periaate.** Brewsterin kulmassa heijastunut säde ja taittunut säde ovat kohtisuorassa toisiaan vastaan. Siitä saadaan Brewsterin laki.
- Ratkaisu 3: **Kaava.** $\tan\alpha_\text{B}=\dfrac{n_2}{n_1}\;\Rightarrow\; n_2=n_1\tan\alpha_\text{B}$
- Ratkaisu 4: **Muunnokset.** Ei tarvita. Taitekertoimella ei ole yksikköä.
- Ratkaisu 5: **Laskeminen.** $n_2=1{,}00\cdot\tan {{al}}^\circ$
- Ratkaisu 6: **Vastaus.** $n_2={{a}}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Kulma on yli $45^\circ$. Siksi aineen taitekerroin on suurempi kuin ilman.
- Virhepalaute kerroin-sin (`sin(al)`): Brewsterin laissa on tangentti, ei sini.
- Virhepalaute kerroin-kaanteinen (`1 / tan(al)`): Osamäärä on väärin päin: $n_2=n_1\tan\alpha_\text{B}$.
- Kuvan vaihtoteksti: Säde tulee ylhäältä sinisen aineen pintaan. Tulevassa säteessä on pisteitä ja nuolia. Heijastuneessa säteessä on vain pisteitä. Aineessa kulkevassa säteessä on enimmäkseen nuolia. Näiden kahden säteen välissä on suora kulma. Katkoviiva on pinnan normaali.

## 19. Malusin laki (fy7-15, `fy7-r-malus`)

### analysaattori

**Esimerkki:** Polarisoitunut valo, jonka intensiteetti on $522\,\text{W/m}^2$, tulee ihanteelliseen polarisaattoriin. Polarisaattorin läpäisysuunta on kulmassa $25{,}7^\circ$ valon polarisaatiosuuntaan nähden. Kuinka suuri on läpi tulleen valon intensiteetti?

**Vastaus:** 424 (yksikkö: W/m^2)

**Suomi** (Malusin laki)

- Tilanne (*): Polarisoitunut valo, jonka intensiteetti on ${{i0}}\,\text{W/m}^2$, tulee ihanteelliseen polarisaattoriin. Polarisaattorin läpäisysuunta on kulmassa ${{al}}^\circ$ valon polarisaatiosuuntaan nähden.
- Kysymys: Kuinka suuri on läpi tulleen valon intensiteetti?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $I_0={{i0}}\,\text{W/m}^2$, $\theta={{al}}^\circ$. Kysytty: intensiteetti $I$.
- Ratkaisu 2: **Periaate.** Polarisaattori päästää läpi vain sähkökentän läpäisysuuntaisen komponentin $E_0\cos\theta$, ja intensiteetti on verrannollinen amplitudin neliöön (Malusin laki).
- Ratkaisu 3: **Kaava.** $I=I_0\cos^2\theta$
- Ratkaisu 4: **Muunnokset.** Ei tarvita: intensiteetti pysyy yksikössä $\text{W/m}^2$.
- Ratkaisu 5: **Sijoitus.** $I={{i0}}\,\text{W/m}^2\cdot\cos^2 {{al}}^\circ$
- Ratkaisu 6: **Vastaus.** $I={{a}}\,\text{W/m}^2$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Läpi tullut intensiteetti on pienempi kuin tuleva.
- Virhepalaute analysaattori-ei-nelio (`i0 * cos(al)`): Malusin laissa kosini korotetaan toiseen potenssiin, koska intensiteetti on verrannollinen amplitudin neliöön.
- Virhepalaute analysaattori-sin (`i0 * sin(al) * sin(al)`): Läpi pääsee läpäisysuuntainen komponentti, joten kaavassa on kosini, ei sini.

**English** (Malus's law)

- Tilanne (*): Polarised light with an intensity of ${{i0}}\,\text{W/m}^2$ enters an ideal polariser. The transmission axis of the polariser is at ${{al}}^\circ$ to the polarisation direction of the light.
- Kysymys: How large is the intensity of the transmitted light?
- Ratkaisu 1: **Given and asked.** Given: $I_0={{i0}}\,\text{W/m}^2$, $\theta={{al}}^\circ$. Asked: the intensity $I$.
- Ratkaisu 2: **Principle.** The polariser passes only the component $E_0\cos\theta$ of the electric field along its axis, and the intensity is proportional to the square of the amplitude (Malus's law).
- Ratkaisu 3: **Formula.** $I=I_0\cos^2\theta$
- Ratkaisu 4: **Conversions.** None needed: the intensity stays in $\text{W/m}^2$.
- Ratkaisu 5: **Substitution.** $I={{i0}}\,\text{W/m}^2\cdot\cos^2 {{al}}^\circ$
- Ratkaisu 6: **Answer.** $I={{a}}\,\text{W/m}^2$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The transmitted intensity is smaller than the incoming one.
- Virhepalaute analysaattori-ei-nelio (`i0 * cos(al)`): Malus's law squares the cosine, because the intensity is proportional to the square of the amplitude.
- Virhepalaute analysaattori-sin (`i0 * sin(al) * sin(al)`): The component along the axis gets through, so the formula has the cosine, not the sine.

**Selkosuomi** (Malusin laki)

- Tilanne (*): Polarisoitunut valo tulee ihanteelliseen polarisaattoriin. Valon intensiteetti on ${{i0}}\,\text{W/m}^2$. Polarisaattorin läpäisysuunta on kulmassa ${{al}}^\circ$ valon värähtelysuuntaan nähden.
- Kysymys: Kuinka suuri on läpi tulevan valon intensiteetti?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $I_0={{i0}}\,\text{W/m}^2$, $\theta={{al}}^\circ$. Kysytty: intensiteetti $I$.
- Ratkaisu 2: **Periaate.** Polarisaattorin läpi pääsee vain sähkökentän osa $E_0\cos\theta$. Intensiteetti on verrannollinen amplitudin (suurimman arvon) neliöön. Tämä on Malusin laki.
- Ratkaisu 3: **Kaava.** $I=I_0\cos^2\theta$
- Ratkaisu 4: **Muunnokset.** Ei tarvita. Intensiteetin yksikkö on $\text{W/m}^2$.
- Ratkaisu 5: **Laskeminen.** $I={{i0}}\,\text{W/m}^2\cdot\cos^2 {{al}}^\circ$
- Ratkaisu 6: **Vastaus.** $I={{a}}\,\text{W/m}^2$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Läpi tullut valo on heikompaa kuin tuleva.
- Virhepalaute analysaattori-ei-nelio (`i0 * cos(al)`): Malusin laissa kosini korotetaan toiseen potenssiin. Intensiteetti on verrannollinen amplitudin neliöön.
- Virhepalaute analysaattori-sin (`i0 * sin(al) * sin(al)`): Läpi pääsee läpäisysuunnan osa. Siksi kaavassa on kosini, ei sini.

### kulma

**Esimerkki:** Polarisoitunut valo, jonka intensiteetti on $988\,\text{W/m}^2$, tulee ihanteelliseen polarisaattoriin. Läpi tulleen valon intensiteetti on $904\,\text{W/m}^2$. Missä kulmassa läpäisysuunta on valon polarisaatiosuuntaan nähden? Vastaa asteina.

**Vastaus:** 17,0 (yksikkö: °)

**Suomi** (Malusin laki)

- Tilanne (*): Polarisoitunut valo, jonka intensiteetti on ${{i0}}\,\text{W/m}^2$, tulee ihanteelliseen polarisaattoriin. Läpi tulleen valon intensiteetti on ${{I}}\,\text{W/m}^2$.
- Kysymys: Missä kulmassa läpäisysuunta on valon polarisaatiosuuntaan nähden? Vastaa asteina.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $I_0={{i0}}\,\text{W/m}^2$, $I={{I}}\,\text{W/m}^2$. Kysytty: kulma $\theta$.
- Ratkaisu 2: **Periaate.** Polarisaattori päästää läpi vain sähkökentän läpäisysuuntaisen komponentin $E_0\cos\theta$, ja intensiteetti on verrannollinen amplitudin neliöön (Malusin laki).
- Ratkaisu 3: **Kaava.** $I=I_0\cos^2\theta\;\Rightarrow\;\cos\theta=\sqrt{\dfrac{I}{I_0}}$
- Ratkaisu 4: **Muunnokset.** Ei tarvita: intensiteetti pysyy yksikössä $\text{W/m}^2$.
- Ratkaisu 5: **Sijoitus.** $\cos\theta=\sqrt{\dfrac{ {{I}}\,\text{W/m}^2}{ {{i0}}\,\text{W/m}^2}}$
- Ratkaisu 6: **Vastaus.** $\theta={{a}}^\circ$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Mitä pienempi osa valosta pääsee läpi, sitä suurempi kulma on.
- Virhepalaute kulma-ei-juuri (`arccos(I / i0)`): Kosini on toisessa potenssissa: ota ensin neliöjuuri suhteesta $I:I_0$.
- Virhepalaute kulma-sin (`arcsin(sqrt(I / i0))`): Käytä kosinia: $\cos^2\theta=I:I_0$.

**English** (Malus's law)

- Tilanne (*): Polarised light with an intensity of ${{i0}}\,\text{W/m}^2$ enters an ideal polariser. The intensity of the transmitted light is ${{I}}\,\text{W/m}^2$.
- Kysymys: At what angle is the transmission axis to the polarisation direction of the light? Answer in degrees.
- Ratkaisu 1: **Given and asked.** Given: $I_0={{i0}}\,\text{W/m}^2$, $I={{I}}\,\text{W/m}^2$. Asked: the angle $\theta$.
- Ratkaisu 2: **Principle.** The polariser passes only the component $E_0\cos\theta$ of the electric field along its axis, and the intensity is proportional to the square of the amplitude (Malus's law).
- Ratkaisu 3: **Formula.** $I=I_0\cos^2\theta\;\Rightarrow\;\cos\theta=\sqrt{\dfrac{I}{I_0}}$
- Ratkaisu 4: **Conversions.** None needed: the intensity stays in $\text{W/m}^2$.
- Ratkaisu 5: **Substitution.** $\cos\theta=\sqrt{\dfrac{ {{I}}\,\text{W/m}^2}{ {{i0}}\,\text{W/m}^2}}$
- Ratkaisu 6: **Answer.** $\theta={{a}}^\circ$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** The smaller the part of the light that gets through, the larger the angle.
- Virhepalaute kulma-ei-juuri (`arccos(I / i0)`): The cosine is squared: take the square root of the ratio $I:I_0$ first.
- Virhepalaute kulma-sin (`arcsin(sqrt(I / i0))`): Use the cosine: $\cos^2\theta=I:I_0$.

**Selkosuomi** (Malusin laki)

- Tilanne (*): Polarisoitunut valo tulee ihanteelliseen polarisaattoriin. Valon intensiteetti on ${{i0}}\,\text{W/m}^2$. Läpi tulevan valon intensiteetti on ${{I}}\,\text{W/m}^2$.
- Kysymys: Missä kulmassa läpäisysuunta on valon värähtelysuuntaan nähden? Vastaa asteina.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $I_0={{i0}}\,\text{W/m}^2$, $I={{I}}\,\text{W/m}^2$. Kysytty: kulma $\theta$.
- Ratkaisu 2: **Periaate.** Polarisaattorin läpi pääsee vain sähkökentän osa $E_0\cos\theta$. Intensiteetti on verrannollinen amplitudin (suurimman arvon) neliöön. Tämä on Malusin laki.
- Ratkaisu 3: **Kaava.** $I=I_0\cos^2\theta\;\Rightarrow\;\cos\theta=\sqrt{\dfrac{I}{I_0}}$
- Ratkaisu 4: **Muunnokset.** Ei tarvita. Intensiteetin yksikkö on $\text{W/m}^2$.
- Ratkaisu 5: **Laskeminen.** $\cos\theta=\sqrt{\dfrac{ {{I}}\,\text{W/m}^2}{ {{i0}}\,\text{W/m}^2}}$
- Ratkaisu 6: **Vastaus.** $\theta={{a}}^\circ$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Mitä vähemmän valoa pääsee läpi, sitä suurempi kulma on.
- Virhepalaute kulma-ei-juuri (`arccos(I / i0)`): Kosini on toiseen potenssiin korotettu. Ota ensin neliöjuuri luvusta $I:I_0$.
- Virhepalaute kulma-sin (`arcsin(sqrt(I / i0))`): Käytä kosinia: $\cos^2\theta=I:I_0$.

### kaksi

![kaksi](../../../assets/pics/fy7/fy7-15-sheets.webp)

**Esimerkki:** Polarisoimaton valo, jonka intensiteetti on $626\,\text{W/m}^2$, kulkee kahden ihanteellisen polarisaattorin läpi. Niiden läpäisysuuntien välinen kulma on $20{,}8^\circ$. Kuinka suuri on valon intensiteetti toisen polarisaattorin jälkeen?

**Vastaus:** 274 (yksikkö: W/m^2)

**Suomi** (Malusin laki)

- Tilanne (*): Polarisoimaton valo, jonka intensiteetti on ${{i0}}\,\text{W/m}^2$, kulkee kahden ihanteellisen polarisaattorin läpi. Niiden läpäisysuuntien välinen kulma on ${{al}}^\circ$.
- Kysymys: Kuinka suuri on valon intensiteetti toisen polarisaattorin jälkeen?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $I_0={{i0}}\,\text{W/m}^2$, $\theta={{al}}^\circ$. Kysytty: intensiteetti $I_2$.
- Ratkaisu 2: **Periaate.** Ensimmäinen polarisaattori päästää läpi puolet polarisoimattoman valon intensiteetistä. Toiseen tulee polarisoitunutta valoa, joten siihen sovelletaan Malusin lakia.
- Ratkaisu 3: **Kaava.** $I_1=\tfrac12 I_0$ ja $I_2=I_1\cos^2\theta\;\Rightarrow\; I_2=\tfrac12 I_0\cos^2\theta$
- Ratkaisu 4: **Muunnokset.** Ei tarvita: intensiteetti pysyy yksikössä $\text{W/m}^2$.
- Ratkaisu 5: **Sijoitus.** $I_2=\tfrac12\cdot{{i0}}\,\text{W/m}^2\cdot\cos^2 {{al}}^\circ$
- Ratkaisu 6: **Vastaus.** $I_2={{a}}\,\text{W/m}^2$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Toisen polarisaattorin jälkeen intensiteetti on enintään puolet alkuperäisestä.
- Virhepalaute kaksi-ei-puolitus (`i0 * cos(al) * cos(al)`): Polarisoimaton valo puolittuu jo ensimmäisessä polarisaattorissa.
- Virhepalaute kaksi-ei-kulmaa (`i0 / 2`): Tämä on intensiteetti ensimmäisen polarisaattorin jälkeen. Ota huomioon myös toinen polarisaattori.
- Kuvan vaihtoteksti: Kaksi paria päällekkäisiä pyöreitä kalvoja, joissa on suoria viivoja. Vasemmassa parissa molempien viivat ovat pystysuoria ja yhteinen alue on hieman tummempi. Oikeassa parissa toisen viivat ovat pystysuoria ja toisen vaakasuoria, ja yhteinen alue on lähes musta.

**English** (Malus's law)

- Tilanne (*): Unpolarised light with an intensity of ${{i0}}\,\text{W/m}^2$ passes through two ideal polarisers. The angle between their transmission axes is ${{al}}^\circ$.
- Kysymys: How large is the intensity of the light after the second polariser?
- Ratkaisu 1: **Given and asked.** Given: $I_0={{i0}}\,\text{W/m}^2$, $\theta={{al}}^\circ$. Asked: the intensity $I_2$.
- Ratkaisu 2: **Principle.** The first polariser passes half of the intensity of unpolarised light. The second receives polarised light, so Malus's law applies to it.
- Ratkaisu 3: **Formula.** $I_1=\tfrac12 I_0$ and $I_2=I_1\cos^2\theta\;\Rightarrow\; I_2=\tfrac12 I_0\cos^2\theta$
- Ratkaisu 4: **Conversions.** None needed: the intensity stays in $\text{W/m}^2$.
- Ratkaisu 5: **Substitution.** $I_2=\tfrac12\cdot{{i0}}\,\text{W/m}^2\cdot\cos^2 {{al}}^\circ$
- Ratkaisu 6: **Answer.** $I_2={{a}}\,\text{W/m}^2$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
- Ratkaisu 7: **Reasonableness.** After the second polariser the intensity is at most half of the original.
- Virhepalaute kaksi-ei-puolitus (`i0 * cos(al) * cos(al)`): Unpolarised light is already halved in the first polariser.
- Virhepalaute kaksi-ei-kulmaa (`i0 / 2`): This is the intensity after the first polariser. Take the second polariser into account too.
- Kuvan vaihtoteksti: Two pairs of overlapping round films with straight lines on them. In the left pair both sets of lines are vertical and the shared area is slightly darker. In the right pair one set is vertical and the other horizontal, and the shared area is almost black.

**Selkosuomi** (Malusin laki)

- Tilanne (*): Polarisoimaton valo kulkee kahden ihanteellisen polarisaattorin läpi. Valon intensiteetti on ${{i0}}\,\text{W/m}^2$. Läpäisysuuntien välinen kulma on ${{al}}^\circ$.
- Kysymys: Kuinka suuri on intensiteetti toisen polarisaattorin jälkeen?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $I_0={{i0}}\,\text{W/m}^2$, $\theta={{al}}^\circ$. Kysytty: intensiteetti $I_2$.
- Ratkaisu 2: **Periaate.** Ensimmäinen polarisaattori päästää puolet polarisoimattomasta valosta läpi. Toiseen tulee polarisoitunutta valoa, joten siihen käytetään Malusin lakia.
- Ratkaisu 3: **Kaava.** $I_1=\tfrac12 I_0$ ja $I_2=I_1\cos^2\theta\;\Rightarrow\; I_2=\tfrac12 I_0\cos^2\theta$
- Ratkaisu 4: **Muunnokset.** Ei tarvita. Intensiteetin yksikkö on $\text{W/m}^2$.
- Ratkaisu 5: **Laskeminen.** $I_2=\tfrac12\cdot{{i0}}\,\text{W/m}^2\cdot\cos^2 {{al}}^\circ$
- Ratkaisu 6: **Vastaus.** $I_2={{a}}\,\text{W/m}^2$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Onko järkevä?** Toisen polarisaattorin jälkeen intensiteetti on korkeintaan puolet alkuperäisestä.
- Virhepalaute kaksi-ei-puolitus (`i0 * cos(al) * cos(al)`): Polarisoimaton valo puolittuu jo ensimmäisessä polarisaattorissa.
- Virhepalaute kaksi-ei-kulmaa (`i0 / 2`): Tämä on intensiteetti ensimmäisen polarisaattorin jälkeen. Ota huomioon myös toinen polarisaattori.
- Kuvan vaihtoteksti: Kaksi paria pyöreitä kalvoja, jotka ovat osin päällekkäin. Vasemmalla molemmissa on pystyviivat, ja yhteinen alue on vähän tummempi. Oikealla toisessa on pystyviivat ja toisessa vaakaviivat, ja yhteinen alue on melkein musta.
