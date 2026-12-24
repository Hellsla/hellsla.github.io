# FY9, osa 3: NYT/UUSI-lista opettajalle (2026-12-23)

Lista kattaa loppulukuraportin `FY9-3.md` virheet ja epäselvät kohdat, jotka eivät vaadi uutta kuvaa tai opettajan linjausta. Tunnukset ovat samat kuin raportissa. NYT ja UUSI on poimittu suoraan tiedostoista; pitkästä kappaleesta näkyvät vain muuttuneet virkkeet.

Turvallisuuskorjaus S1 (pankki p-24) ja F1 (pankki p-26) ovat omassa luonnoksessaan #1984, joka yhdistetään ensin.

**Opettajan päätettäväksi jäävät:** S3, T1 ja M5 (vaativat muutoksen kuvaan) ja M6 (kuvaajan vaihtotekstin linja). Raportin 25 pientä huomiota eivät ole mukana.

**Tila:** opettaja hyväksyi 2026-12-23 (B 846, `docs/hyvaksynnat.md`).

## S2. Pankki fy9-sahkokentta, p-6: origosuoran perustelu

**Miksi:** Kenttä ei ole kaikkialla sama. Suora johtuu siitä, että pallo pysyy samassa kohdassa, kun sen varausta muutetaan.

### fi

`content/fi/FY9/pankki/fy9-sahkokentta.json`, ratkaisu

**NYT:**

> Pisteet ovat origon kautta kulkevalla suoralla, koska kenttä on joka kohdassa sama.

**UUSI:**

> Pisteet ovat origon kautta kulkevalla suoralla, koska pallo on aina samassa kohdassa ja kenttä siinä pysyy samana.

## T2. Tasavirta, tarkistus 2: lähdejännitteen virhevastaukset

**Miksi:** Vanha virhevastaus 4,40 V oli alle 5 %:n päässä oikeasta, joten sivu sanoi "Lähellä" eikä näyttänyt virheen omaa palautetta. Uudet virhevastaukset ovat yli 6 %:n päässä. Sisäinen resistanssi on yhä 0,60 Ω.

### fi

`content/fi/units/fy9-tasavirta/inquiry.json`, tehtävä

**NYT:**

> Taskulampun paristosta otetaan ensin $0{,}30\,\text{A}$, jolloin napajännite on $4{,}40\,\text{V}$, ja sitten $0{,}80\,\text{A}$, jolloin napajännite on $4{,}10\,\text{V}$.

**UUSI:**

> Taskulampun paristosta otetaan ensin $0{,}50\,\text{A}$, jolloin napajännite on $4{,}30\,\text{V}$, ja sitten $1{,}00\,\text{A}$, jolloin napajännite on $4{,}00\,\text{V}$.

`content/fi/units/fy9-tasavirta/inquiry.json`, oikea vastaus

**NYT:**

> 4.58

**UUSI:**

> 4.6

`content/fi/units/fy9-tasavirta/inquiry.json`, vihje

**NYT:**

> $R_\text{s} = \tfrac{4{,}40\,\text{V} - 4{,}10\,\text{V}}{0{,}80\,\text{A} - 0{,}30\,\text{A}} = 0{,}60\,\Omega$, ja $E = U + R_\text{s} I$.

**UUSI:**

> $R_\text{s} = \tfrac{4{,}30\,\text{V} - 4{,}00\,\text{V}}{1{,}00\,\text{A} - 0{,}50\,\text{A}} = 0{,}60\,\Omega$, ja $E = U + R_\text{s} I$.

`content/fi/units/fy9-tasavirta/inquiry.json`, virhevastaus

**NYT:**

> 4.4

**UUSI:**

> 4.3

`content/fi/units/fy9-tasavirta/inquiry.json`, palaute

**NYT:**

> Tämä on napajännite virralla $0{,}30\,\text{A}$.

**UUSI:**

> Tämä on napajännite virralla $0{,}50\,\text{A}$.

`content/fi/units/fy9-tasavirta/inquiry.json`, virhevastaus

**NYT:**

> 4.25

**UUSI:**

> 4.15

`content/fi/units/fy9-tasavirta/inquiry.json`, ratkaisu

**NYT:**

> **Annettu:** $I_1 = 0{,}30\,\text{A}$ ja $U_1 = 4{,}40\,\text{V}$, $I_2 = 0{,}80\,\text{A}$ ja $U_2 = 4{,}10\,\text{V}$
>
> **Kysytty:** pariston lähdejännite $E$
>
> **Periaate:** Paristoa kuvataan lähteellä, jonka lähdejännite $E$ ja sisäinen resistanssi $R_\text{s}$ pysyvät vakioina (luku *Lähdejännite ja sisäinen resistanssi*).

**UUSI:**

> **Annettu:** $I_1 = 0{,}50\,\text{A}$ ja $U_1 = 4{,}30\,\text{V}$, $I_2 = 1{,}00\,\text{A}$ ja $U_2 = 4{,}00\,\text{V}$
>
> **Kysytty:** pariston lähdejännite $E$
>
> **Periaate:** Paristoa kuvataan lähteellä, jonka lähdejännite $E$ ja sisäinen resistanssi $R_\text{s}$ pysyvät vakioina (luku *Lähdejännite ja sisäinen resistanssi*).

`content/fi/units/fy9-tasavirta/inquiry.json`, ratkaisu

**NYT:**

> **Sijoitus:** $R_\text{s} = \dfrac{4{,}40\,\text{V} - 4{,}10\,\text{V}}{0{,}80\,\text{A} - 0{,}30\,\text{A}} = \dfrac{0{,}30\,\text{V}}{0{,}50\,\text{A}} = 0{,}60\,\Omega$ ja $E = 4{,}40\,\text{V} + 0{,}60\,\Omega \cdot 0{,}30\,\text{A} = 4{,}58\,\text{V}$
>
> **Vastaus:** $E \approx 4{,}58\,\text{V}$, kolme merkitsevää numeroa kuten napajännitteet: korjaus $0{,}18\,\text{V}$ lisätään sadasosan tarkkuudella tunnettuun jännitteeseen.

**UUSI:**

> **Sijoitus:** $R_\text{s} = \dfrac{4{,}30\,\text{V} - 4{,}00\,\text{V}}{1{,}00\,\text{A} - 0{,}50\,\text{A}} = \dfrac{0{,}30\,\text{V}}{0{,}50\,\text{A}} = 0{,}60\,\Omega$ ja $E = 4{,}30\,\text{V} + 0{,}60\,\Omega \cdot 0{,}50\,\text{A} = 4{,}60\,\text{V}$
>
> **Vastaus:** $E \approx 4{,}60\,\text{V}$, kolme merkitsevää numeroa kuten napajännitteet: korjaus $0{,}30\,\text{V}$ lisätään sadasosan tarkkuudella tunnettuun jännitteeseen.

`content/fi/units/fy9-tasavirta/inquiry.json`, ratkaisu

**NYT:**

> $$
> \begin{aligned}
> &4{,}10\,\text{V} + 0{,}60\,\Omega \cdot 0{,}80\,\text{A} \\
> &= 4{,}58\,\text{V}
> \end{aligned}
> $$.

**UUSI:**

> $$
> \begin{aligned}
> &4{,}00\,\text{V} + 0{,}60\,\Omega \cdot 1{,}00\,\text{A} \\
> &= 4{,}60\,\text{V}
> \end{aligned}
> $$.

### en

`content/en/units/fy9-tasavirta/inquiry.json`, tehtävä

**NYT:**

> When $0.30\,\text{A}$ is drawn from a torch battery, its terminal voltage is $4.40\,\text{V}$; when $0.80\,\text{A}$ is drawn, it is $4.10\,\text{V}$.

**UUSI:**

> When $0.50\,\text{A}$ is drawn from a torch battery, its terminal voltage is $4.30\,\text{V}$; when $1.00\,\text{A}$ is drawn, it is $4.00\,\text{V}$.

`content/en/units/fy9-tasavirta/inquiry.json`, oikea vastaus

**NYT:**

> 4.58

**UUSI:**

> 4.6

`content/en/units/fy9-tasavirta/inquiry.json`, vihje

**NYT:**

> $R_\text{s} = \tfrac{4.40\,\text{V} - 4.10\,\text{V}}{0.80\,\text{A} - 0.30\,\text{A}} = 0.60\,\Omega$, and $E = U + R_\text{s} I$.

**UUSI:**

> $R_\text{s} = \tfrac{4.30\,\text{V} - 4.00\,\text{V}}{1.00\,\text{A} - 0.50\,\text{A}} = 0.60\,\Omega$, and $E = U + R_\text{s} I$.

`content/en/units/fy9-tasavirta/inquiry.json`, virhevastaus

**NYT:**

> 4.4

**UUSI:**

> 4.3

`content/en/units/fy9-tasavirta/inquiry.json`, palaute

**NYT:**

> This is the terminal voltage at a current of $0.30\,\text{A}$.

**UUSI:**

> This is the terminal voltage at a current of $0.50\,\text{A}$.

`content/en/units/fy9-tasavirta/inquiry.json`, virhevastaus

**NYT:**

> 4.25

**UUSI:**

> 4.15

`content/en/units/fy9-tasavirta/inquiry.json`, ratkaisu

**NYT:**

> **Given:** $I_1 = 0.30\,\text{A}$ and $U_1 = 4.40\,\text{V}$, $I_2 = 0.80\,\text{A}$ and $U_2 = 4.10\,\text{V}$
>
> **Find:** the emf $E$ of the battery
>
> **Principle:** The battery is described by a source whose emf $E$ and internal resistance $R_\text{s}$ stay constant (chapter *Electromotive force and internal resistance*).

**UUSI:**

> **Given:** $I_1 = 0.50\,\text{A}$ and $U_1 = 4.30\,\text{V}$, $I_2 = 1.00\,\text{A}$ and $U_2 = 4.00\,\text{V}$
>
> **Find:** the emf $E$ of the battery
>
> **Principle:** The battery is described by a source whose emf $E$ and internal resistance $R_\text{s}$ stay constant (chapter *Electromotive force and internal resistance*).

`content/en/units/fy9-tasavirta/inquiry.json`, ratkaisu

**NYT:**

> **Substitution:** $R_\text{s} = \dfrac{4.40\,\text{V} - 4.10\,\text{V}}{0.80\,\text{A} - 0.30\,\text{A}} = \dfrac{0.30\,\text{V}}{0.50\,\text{A}} = 0.60\,\Omega$ and $E = 4.40\,\text{V} + 0.60\,\Omega \cdot 0.30\,\text{A} = 4.58\,\text{V}$
>
> **Answer:** $E \approx 4.58\,\text{V}$, three significant figures like the terminal voltages: the correction $0.18\,\text{V}$ is added to a voltage known to the nearest hundredth.

**UUSI:**

> **Substitution:** $R_\text{s} = \dfrac{4.30\,\text{V} - 4.00\,\text{V}}{1.00\,\text{A} - 0.50\,\text{A}} = \dfrac{0.30\,\text{V}}{0.50\,\text{A}} = 0.60\,\Omega$ and $E = 4.30\,\text{V} + 0.60\,\Omega \cdot 0.50\,\text{A} = 4.60\,\text{V}$
>
> **Answer:** $E \approx 4.60\,\text{V}$, three significant figures like the terminal voltages: the correction $0.30\,\text{V}$ is added to a voltage known to the nearest hundredth.

`content/en/units/fy9-tasavirta/inquiry.json`, ratkaisu

**NYT:**

> $$
> \begin{aligned}
> &4.10\,\text{V} + 0.60\,\Omega \cdot 0.80\,\text{A} \\
> &= 4.58\,\text{V}
> \end{aligned}
> $$.

**UUSI:**

> $$
> \begin{aligned}
> &4.00\,\text{V} + 0.60\,\Omega \cdot 1.00\,\text{A} \\
> &= 4.60\,\text{V}
> \end{aligned}
> $$.

### fi-easy (helppo suomi)

`content/fi-easy/units/fy9-tasavirta/inquiry.json`, tehtävä

**NYT:**

> Taskulampun paristosta otetaan ensin $0{,}30\,\text{A}$. Silloin napajännite on $4{,}40\,\text{V}$. Sitten paristosta otetaan $0{,}80\,\text{A}$. Silloin napajännite on $4{,}10\,\text{V}$.

**UUSI:**

> Taskulampun paristosta otetaan ensin $0{,}50\,\text{A}$. Silloin napajännite on $4{,}30\,\text{V}$. Sitten paristosta otetaan $1{,}00\,\text{A}$. Silloin napajännite on $4{,}00\,\text{V}$.

`content/fi-easy/units/fy9-tasavirta/inquiry.json`, oikea vastaus

**NYT:**

> 4.58

**UUSI:**

> 4.6

`content/fi-easy/units/fy9-tasavirta/inquiry.json`, vihje

**NYT:**

> $R_\text{s} = \tfrac{4{,}40\,\text{V} - 4{,}10\,\text{V}}{0{,}80\,\text{A} - 0{,}30\,\text{A}} = 0{,}60\,\Omega$, ja $E = U + R_\text{s} I$.

**UUSI:**

> $R_\text{s} = \tfrac{4{,}30\,\text{V} - 4{,}00\,\text{V}}{1{,}00\,\text{A} - 0{,}50\,\text{A}} = 0{,}60\,\Omega$, ja $E = U + R_\text{s} I$.

`content/fi-easy/units/fy9-tasavirta/inquiry.json`, virhevastaus

**NYT:**

> 4.4

**UUSI:**

> 4.3

`content/fi-easy/units/fy9-tasavirta/inquiry.json`, palaute

**NYT:**

> Tämä on napajännite, kun virta on $0{,}30\,\text{A}$.

**UUSI:**

> Tämä on napajännite, kun virta on $0{,}50\,\text{A}$.

`content/fi-easy/units/fy9-tasavirta/inquiry.json`, virhevastaus

**NYT:**

> 4.25

**UUSI:**

> 4.15

`content/fi-easy/units/fy9-tasavirta/inquiry.json`, ratkaisu

**NYT:**

> **Annettu:** $I_1 = 0{,}30\,\text{A}$ ja $U_1 = 4{,}40\,\text{V}$, $I_2 = 0{,}80\,\text{A}$ ja $U_2 = 4{,}10\,\text{V}$
>
> **Kysytty:** pariston lähdejännite $E$
>
> **Periaate:** Paristoa kuvataan lähteellä, jonka lähdejännite $E$ ja sisäinen resistanssi $R_\text{s}$ pysyvät vakioina eli samoina (luku *Lähdejännite ja sisäinen resistanssi*).

**UUSI:**

> **Annettu:** $I_1 = 0{,}50\,\text{A}$ ja $U_1 = 4{,}30\,\text{V}$, $I_2 = 1{,}00\,\text{A}$ ja $U_2 = 4{,}00\,\text{V}$
>
> **Kysytty:** pariston lähdejännite $E$
>
> **Periaate:** Paristoa kuvataan lähteellä, jonka lähdejännite $E$ ja sisäinen resistanssi $R_\text{s}$ pysyvät vakioina eli samoina (luku *Lähdejännite ja sisäinen resistanssi*).

`content/fi-easy/units/fy9-tasavirta/inquiry.json`, ratkaisu

**NYT:**

> **Sijoitus:** $R_\text{s} = \dfrac{4{,}40\,\text{V} - 4{,}10\,\text{V}}{0{,}80\,\text{A} - 0{,}30\,\text{A}} = \dfrac{0{,}30\,\text{V}}{0{,}50\,\text{A}} = 0{,}60\,\Omega$ ja $E = 4{,}40\,\text{V} + 0{,}60\,\Omega \cdot 0{,}30\,\text{A} = 4{,}58\,\text{V}$
>
> **Vastaus:** $E \approx 4{,}58\,\text{V}$, kolme merkitsevää numeroa kuten napajännitteissä. Korjaus $0{,}18\,\text{V}$ lisätään jännitteeseen, joka tunnetaan sadasosan tarkkuudella.

**UUSI:**

> **Sijoitus:** $R_\text{s} = \dfrac{4{,}30\,\text{V} - 4{,}00\,\text{V}}{1{,}00\,\text{A} - 0{,}50\,\text{A}} = \dfrac{0{,}30\,\text{V}}{0{,}50\,\text{A}} = 0{,}60\,\Omega$ ja $E = 4{,}30\,\text{V} + 0{,}60\,\Omega \cdot 0{,}50\,\text{A} = 4{,}60\,\text{V}$
>
> **Vastaus:** $E \approx 4{,}60\,\text{V}$, kolme merkitsevää numeroa kuten napajännitteissä. Korjaus $0{,}30\,\text{V}$ lisätään jännitteeseen, joka tunnetaan sadasosan tarkkuudella.

`content/fi-easy/units/fy9-tasavirta/inquiry.json`, ratkaisu

**NYT:**

> $$
> \begin{aligned}
> &4{,}10\,\text{V} + 0{,}60\,\Omega \cdot 0{,}80\,\text{A} \\
> &= 4{,}58\,\text{V}
> \end{aligned}
> $$.

**UUSI:**

> $$
> \begin{aligned}
> &4{,}00\,\text{V} + 0{,}60\,\Omega \cdot 1{,}00\,\text{A} \\
> &= 4{,}60\,\text{V}
> \end{aligned}
> $$.

## M1. Magnetismi ja valo, s12 a: muuntamattoman etäisyyden kerroin

**Miksi:** 1 m = 100 cm, joten kenttä E = U/d tulee sata kertaa liian pieneksi.

### fi

`content/fi/units/fy9-magnetismi-valo/sovella/solutions.md`, rivi 984

**NYT:**

> - a-kohdassa etäisyys jätetään muuntamatta senttimetreistä metreiksi, jolloin sähkökenttä on tuhat kertaa liian pieni.

**UUSI:**

> - a-kohdassa etäisyys jätetään muuntamatta senttimetreistä metreiksi, jolloin sähkökenttä on sata kertaa liian pieni.

### en

`content/en/units/fy9-magnetismi-valo/sovella/solutions.md`, rivi 984

**NYT:**

> - In part a the distance is not converted from centimetres to metres, so the electric field is a thousand times too small.

**UUSI:**

> - In part a the distance is not converted from centimetres to metres, so the electric field is a hundred times too small.

### fi-easy (helppo suomi)

`content/fi-easy/units/fy9-magnetismi-valo/sovella/solutions.md`, rivi 984

**NYT:**

> Silloin sähkökenttä on tuhat kertaa liian pieni.

**UUSI:**

> Silloin sähkökenttä on sata kertaa liian pieni.

## M2. Magnetismi ja valo, s14 a: huipusta huippuun -arvon kerroin

**Miksi:** Huipusta huippuun -arvo on kaksi kertaa huippuarvo.

### fi

`content/fi/units/fy9-magnetismi-valo/sovella/solutions.md`, rivi 1156

**NYT:**

> - a-kohdassa huipusta huippuun -arvoa pidetään huippuarvona, jolloin tehollinen arvo on $\sqrt{2}$ kertaa liian suuri ($24{,}0\,\text{V}$).

**UUSI:**

> - a-kohdassa huipusta huippuun -arvoa pidetään huippuarvona, jolloin tehollinen arvo on kaksi kertaa liian suuri ($24{,}0\,\text{V}$).

### en

`content/en/units/fy9-magnetismi-valo/sovella/solutions.md`, rivi 1156

**NYT:**

> - In part a the peak-to-peak value is taken as the peak value, so the effective value is a factor of $\sqrt{2}$ too large ($24.0\,\text{V}$).

**UUSI:**

> - In part a the peak-to-peak value is taken as the peak value, so the effective value is too large by a factor of two ($24.0\,\text{V}$).

### fi-easy (helppo suomi)

`content/fi-easy/units/fy9-magnetismi-valo/sovella/solutions.md`, rivi 1156

**NYT:**

> Silloin tehollinen arvo on $\sqrt{2}$ kertaa liian suuri ($24{,}0\,\text{V}$).

**UUSI:**

> Silloin tehollinen arvo on kaksi kertaa liian suuri ($24{,}0\,\text{V}$).

## M3. Magnetismi ja valo, opettajan ohje: tehtävä- ja pistemäärät

**Miksi:** Sarjassa on 16 tehtävää: 2 · 20 + 14 · 15 = 250 pistettä.

### fi

`content/fi/units/fy9-magnetismi-valo/teacher.md`, rivi 9

**NYT:**

> Tehtävän loppu ja muut kahdeksan tehtävää ovat kotitehtäviä, kaksi tai kolme kerrallaan ennen seuraavaa tuntia.

**UUSI:**

> Tehtävän loppu ja muut viisitoista tehtävää ovat kotitehtäviä, kaksi tai kolme kerrallaan ennen seuraavaa tuntia.

`content/fi/units/fy9-magnetismi-valo/teacher.md`, rivi 33

**NYT:**

> Pisteet noudattavat ylioppilaskokeen jakoa: kuvaaja- ja sovitustehtävä *Suoran johtimen magneettikenttä* on Osa III:n tyyppinen ($20$ pistettä), seitsemän muuta tehtävää ovat Osa II:n tyyppisiä ($15$ pistettä kukin) ja viimeinen, *Käämin vuo ja induktiovirta*, on lyhyempi ($12$ pistettä); pisteitä on yhteensä $137$.

**UUSI:**

> Pisteet noudattavat ylioppilaskokeen jakoa: tehtävät *Suoran johtimen magneettikenttä* ja *Magneetin putoaminen käämin läpi* ovat Osa III:n tyyppisiä ($20$ pistettä kumpikin), ja muut neljätoista tehtävää ovat Osa II:n tyyppisiä ($15$ pistettä kukin); pisteitä on yhteensä $250$.

### en

`content/en/units/fy9-magnetismi-valo/teacher.md`, rivi 9

**NYT:**

> The rest of the problem and the other eight problems are homework, two or three at a time before the next lesson.

**UUSI:**

> The rest of the problem and the other fifteen problems are homework, two or three at a time before the next lesson.

`content/en/units/fy9-magnetismi-valo/teacher.md`, rivi 33

**NYT:**

> The points follow the division of the matriculation exam: the graph and fitting problem *The magnetic field of a straight wire* is of the Part III type ($20$ points), seven others of the Part II type ($15$ points each), and the last one, *Flux through a coil and the induced current*, is shorter ($12$ points); $137$ points in total.

**UUSI:**

> The points follow the division of the matriculation exam: the problems *The magnetic field of a straight wire* and *A magnet falling through a coil* are of the Part III type ($20$ points each), and the other fourteen are of the Part II type ($15$ points each); $250$ points in total.

### fi-easy (helppo suomi)

`content/fi-easy/units/fy9-magnetismi-valo/teacher.md`, rivi 9

**NYT:**

> Tehtävän loppu ja muut kahdeksan tehtävää ovat kotitehtäviä.

**UUSI:**

> Tehtävän loppu ja muut viisitoista tehtävää ovat kotitehtäviä.

`content/fi-easy/units/fy9-magnetismi-valo/teacher.md`, rivi 34

**NYT:**

> Kuvaaja- ja sovitustehtävä *Suoran johtimen magneettikenttä* on Osa III:n tyyppinen ($20$ pistettä). Seitsemän muuta tehtävää on Osa II:n tyyppisiä ($15$ pistettä kukin). Viimeinen tehtävä, *Käämin vuo ja induktiovirta*, on lyhyempi ($12$ pistettä). Yhteensä pisteitä on $137$.

**UUSI:**

> Tehtävät *Suoran johtimen magneettikenttä* ja *Magneetin putoaminen käämin läpi* ovat Osa III:n tyyppisiä ($20$ pistettä kumpikin). Muut neljätoista tehtävää ovat Osa II:n tyyppisiä ($15$ pistettä kukin). Yhteensä pisteitä on $250$.

## M4. Magnetismi ja valo, s8, s11, s12 ja s13: vastauskenttä pois jatkokohdista

**Miksi:** Kohta jatkaa saman tehtävän aiempaa kohtaa, joten aiemman kohdan virhe toistuisi siinä. Muut sarjat jättävät kentän pois samasta syystä.

### fi

`content/fi/units/fy9-magnetismi-valo/sovella/tasks.json`: kohdat s8 c, s11 c, s11 e, s12 b, s12 c, s13 b, s13 d

**NYT:** kohdassa on vastauskenttä.

**UUSI:** kohdassa ei ole vastauskenttää (`"check": false`). Tehtävä, ratkaisu ja pisteytys eivät muutu.

### en

`content/en/units/fy9-magnetismi-valo/sovella/tasks.json`: kohdat s8 c, s11 c, s11 e, s12 b, s12 c, s13 b, s13 d

**NYT:** kohdassa on vastauskenttä.

**UUSI:** kohdassa ei ole vastauskenttää (`"check": false`). Tehtävä, ratkaisu ja pisteytys eivät muutu.

### fi-easy (helppo suomi)

`content/fi-easy/units/fy9-magnetismi-valo/sovella/tasks.json`: kohdat s8 c, s11 c, s11 e, s12 b, s12 c, s13 b, s13 d

**NYT:** kohdassa on vastauskenttä.

**UUSI:** kohdassa ei ole vastauskenttää (`"check": false`). Tehtävä, ratkaisu ja pisteytys eivät muutu.

## F2. Moderni fysiikka, opettajan ohje: pistemäärät ja aineistot

**Miksi:** Sarjassa on yhdeksän tehtävää: 20 + 8 · 15 = 140 pistettä. Fuusiotehtävän energiat ovat todellisesta kokeesta.

### fi

`content/fi/units/fy9-moderni/teacher.md`, rivi 33

**NYT:**

> Pisteet noudattavat ylioppilaskokeen jakoa: kuvaaja- ja sovitustehtävä *Valosähköinen ilmiö ja Planckin vakio* on Osa III:n tyyppinen ($20$ pistettä), kuusi muuta Osa II:n tyyppisiä ($15$ pistettä kukin) ja kaksi viimeistä lyhyempiä ($13$ pistettä kumpikin), yhteensä $136$ pistettä.

**UUSI:**

> Pisteet noudattavat ylioppilaskokeen jakoa: kuvaaja- ja sovitustehtävä *Valosähköinen ilmiö ja Planckin vakio* on Osa III:n tyyppinen ($20$ pistettä) ja kahdeksan muuta Osa II:n tyyppisiä ($15$ pistettä kukin), yhteensä $140$ pistettä.

`content/fi/units/fy9-moderni/teacher.md`, rivi 33

**NYT:**

> Kaikki aineistot ovat keksittyjä esimerkkejä, eivät todellisia mittauksia.

**UUSI:**

> Aineistot ovat keksittyjä esimerkkejä, eivät todellisia mittauksia, paitsi tehtävässä *Tuottiko fuusioreaktori enemmän energiaa kuin kulutti?*, jonka energiat ovat todellisesta kokeesta (Yle Uutiset 12.12.2022).

### en

`content/en/units/fy9-moderni/teacher.md`, rivi 33

**NYT:**

> The points follow the matriculation exam: the graph and fitting problem *The photoelectric effect and the Planck constant* is of the Part III type ($20$ points), six others of the Part II type ($15$ points each) and the last two shorter ($13$ points each), $136$ points in all.

**UUSI:**

> The points follow the matriculation exam: the graph and fitting problem *The photoelectric effect and the Planck constant* is of the Part III type ($20$ points) and the eight others of the Part II type ($15$ points each), $140$ points in all.

`content/en/units/fy9-moderni/teacher.md`, rivi 33

**NYT:**

> All the data are invented examples, not real measurements.

**UUSI:**

> The data are invented examples, not real measurements, except in the problem *Did the fusion reactor produce more energy than it used?*, whose energies come from a real experiment (Yle News 12 December 2022).

### fi-easy (helppo suomi)

`content/fi-easy/units/fy9-moderni/teacher.md`, rivi 33

**NYT:**

> Kuusi muuta on Osa II:n tyyppisiä ($15$ pistettä kukin). Kaksi viimeistä on lyhyempiä ($13$ pistettä kumpikin). Yhteensä pisteitä on $136$.

**UUSI:**

> Kahdeksan muuta on Osa II:n tyyppisiä ($15$ pistettä kukin). Yhteensä pisteitä on $140$.

`content/fi-easy/units/fy9-moderni/teacher.md`, rivi 33

**NYT:**

> Kaikki aineistot ovat keksittyjä esimerkkejä, eivät todellisia mittauksia.

**UUSI:**

> Aineistot ovat keksittyjä esimerkkejä, eivät todellisia mittauksia. Poikkeus on tehtävä *Tuottiko fuusioreaktori enemmän energiaa kuin kulutti?*. Sen energiat ovat todellisesta kokeesta (Yle Uutiset 12.12.2022).

## F3. Moderni fysiikka, s8 b, s8 d ja s9 c: vastauskenttä pois jatkokohdista

**Miksi:** Sama syy kuin kohdassa M4.

### fi

`content/fi/units/fy9-moderni/sovella/tasks.json`: kohdat s8 b, s8 d, s9 c

**NYT:** kohdassa on vastauskenttä.

**UUSI:** kohdassa ei ole vastauskenttää (`"check": false`). Tehtävä, ratkaisu ja pisteytys eivät muutu.

### en

`content/en/units/fy9-moderni/sovella/tasks.json`: kohdat s8 b, s8 d, s9 c

**NYT:** kohdassa on vastauskenttä.

**UUSI:** kohdassa ei ole vastauskenttää (`"check": false`). Tehtävä, ratkaisu ja pisteytys eivät muutu.

### fi-easy (helppo suomi)

`content/fi-easy/units/fy9-moderni/sovella/tasks.json`: kohdat s8 b, s8 d, s9 c

**NYT:** kohdassa on vastauskenttä.

**UUSI:** kohdassa ei ole vastauskenttää (`"check": false`). Tehtävä, ratkaisu ja pisteytys eivät muutu.

## F4. Moderni fysiikka, tarkistus 3: vety ja helium eivät ole kuvaajassa

**Miksi:** Mallivastaus viittasi pisteisiin, joita kuvaajassa ei ole.

### fi

`content/fi/units/fy9-moderni/inquiry.json`, mallivastaus

**NYT:**

> Kun vety fuusioituu heliumiksi, nukleonit siirtyvät vasemmasta reunasta ylöspäin.

**UUSI:**

> Vety ja helium ovat niin kevyitä, että ne jäävät kuvaajan vasemman reunan ulkopuolelle. Kuvaaja kuitenkin nousee kevyistä ytimistä kohti huippua, joten sidosenergia nukleonia kohti kasvaa myös, kun vety fuusioituu heliumiksi.

### en

`content/en/units/fy9-moderni/inquiry.json`, mallivastaus

**NYT:**

> When hydrogen fuses into helium, the nucleons move upwards from the left edge.

**UUSI:**

> Hydrogen and helium are so light that they lie beyond the left edge of the graph. The graph rises from the light nuclei towards the peak, however, so the binding energy per nucleon also increases when hydrogen fuses into helium.

### fi-easy (helppo suomi)

`content/fi-easy/units/fy9-moderni/inquiry.json`, mallivastaus

**NYT:**

> Kun vety fuusioituu heliumiksi, nukleonit siirtyvät kuvaajan vasemmasta reunasta ylöspäin.

**UUSI:**

> Vety ja helium ovat hyvin kevyitä. Siksi ne eivät näy kuvaajassa. Kuvaaja nousee kevyistä ytimistä kohti huippua. Siksi sidosenergia nukleonia kohti kasvaa myös, kun vety fuusioituu heliumiksi.

## H1. Harjoituskoe, s9 a: tehtävänanto vastaa nyt pisteytystä

**Miksi:** Pisteohje antoi pisteitä jatketusta mallista ja vakioiden merkityksestä, joita tehtävä ei pyytänyt.

### fi

`content/fi/units/fy9-harjoituskoe/sovella/tasks.json`, kohta

**NYT:**

> (ei ollut)

**UUSI:**

> Jatka mallia kuvaajassa syvyyteen $6{,}0\,\text{km}$ ja kerro, mitä sovitteen vakiot tarkoittavat.

### en

`content/en/units/fy9-harjoituskoe/sovella/tasks.json`, kohta

**NYT:**

> (ei ollut)

**UUSI:**

> Extend the model on the graph to a depth of $6.0\,\text{km}$ and state what the constants of the fit mean.

### fi-easy (helppo suomi)

`content/fi-easy/units/fy9-harjoituskoe/sovella/tasks.json`, kohta

**NYT:**

> (ei ollut)

**UUSI:**

> Jatka mallia kuvaajassa syvyyteen $6{,}0\,\text{km}$. Kerro myös, mitä sovitteen vakiot tarkoittavat.

## H2. Harjoituskoe, ohje: koetila laskee pisteet

**Miksi:** Koetila laskee pisteet yhteen, mutta ohje kielsi sen.

### fi

`content/fi/units/fy9-harjoituskoe/unit.md`, rivi 316

**NYT:**

> Sivu ei laske pisteitä puolestasi.

**UUSI:**

> Jos käytät koetilaa, sivu laskee pisteet yhteen, kun olet merkinnyt pisteytysohjeen kohdat. Muuten laske pisteet itse.

### en

`content/en/units/fy9-harjoituskoe/unit.md`, rivi 316

**NYT:**

> The page does not add up the points for you.

**UUSI:**

> If you use the exam mode, the page adds up the points once you have ticked the criteria of the marking guide. Otherwise add them up yourself.

### fi-easy (helppo suomi)

`content/fi-easy/units/fy9-harjoituskoe/unit.md`, rivi 316

**NYT:**

> Sivu ei laske pisteitä puolestasi.

**UUSI:**

> Jos käytät koetilaa, sivu laskee pisteet yhteen. Merkitse ensin pisteytysohjeen kohdat. Jos et käytä koetilaa, laske pisteet itse.

## H3. Harjoituskoe, opettajan ohje: mitä tallentuu

**Miksi:** Sivu tallentaa vastaukset ja pisteet selaimeen.

### fi

`content/fi/units/fy9-harjoituskoe/teacher.md`, rivi 32

**NYT:**

> - Sivu ei tallenna vastauksia eikä pisteitä mihinkään; tulokset näkee vain opiskelija itse.

**UUSI:**

> - Sivu ei lähetä vastauksia eikä pisteitä mihinkään. Sivu tallentaa ne vain opiskelijan omaan selaimeen, joten yhteiskäyttöisellä koneella seuraava käyttäjä voi nähdä ne.

### en

`content/en/units/fy9-harjoituskoe/teacher.md`, rivi 32

**NYT:**

> - The page does not save the answers or the points anywhere; only the student sees the results.

**UUSI:**

> - The page does not send the answers or the points anywhere. The page saves them only in the student's own browser, so on a shared computer the next user may see them.

### fi-easy (helppo suomi)

`content/fi-easy/units/fy9-harjoituskoe/teacher.md`, rivi 33

**NYT:**

> - Sivu ei tallenna vastauksia eikä pisteitä mihinkään; tulokset näkee vain opiskelija itse.

**UUSI:**

> - Sivu ei lähetä vastauksia eikä pisteitä mihinkään. Sivu tallentaa ne vain opiskelijan omaan selaimeen. Jos kone on yhteinen, seuraava käyttäjä voi nähdä ne.

## H4. Harjoituskoe, s5 e: valaisin näyttää olevan lähempänä pintaa

**Miksi:** "Matalammalla" luetaan helposti "alempana", vaikka valaisin näyttää olevan todellista paikkaansa ylempänä. Englannin teksti oli jo oikein.

### fi

`content/fi/units/fy9-harjoituskoe/sovella/solutions.md`, rivi 282

**NYT:**

> **Kysytty:** miksi valaisin näyttää reunalta katsottuna matalammalla kuin se on

**UUSI:**

> **Kysytty:** miksi valaisin näyttää reunalta katsottuna olevan lähempänä pintaa kuin se on

`content/fi/units/fy9-harjoituskoe/sovella/tasks.json`, perustelu

**NYT:**

> Silmä jatkaa taittuneita säteitä suoraan taaksepäin, ja ne näyttävät lähtevän matalammalta.

**UUSI:**

> Silmä jatkaa taittuneita säteitä suoraan taaksepäin, ja ne näyttävät lähtevän valaisimen todellisen paikan yläpuolelta.

### fi-easy (helppo suomi)

`content/fi-easy/units/fy9-harjoituskoe/sovella/solutions.md`, rivi 282

**NYT:**

> **Kysytty:** miksi valaisin näyttää reunalta katsottuna matalammalla kuin se on

**UUSI:**

> **Kysytty:** miksi valaisin näyttää reunalta katsottuna olevan lähempänä pintaa kuin se on

`content/fi-easy/units/fy9-harjoituskoe/sovella/tasks.json`, perustelu

**NYT:**

> Siksi säteet näyttävät tulevan matalammalta.

**UUSI:**

> Siksi säteet näyttävät tulevan valaisimen todellisen paikan yläpuolelta.

## K1. Esimerkkikoe, kertaustesti 19: taitekulman virhepalautteet

**Miksi:** Vanha virhevastaus 30,08° oli alle 5 %:n päässä oikeasta (28,9°), joten sen palaute ei näkynyt koskaan. Uusi virhevastaus on 6 %:n päässä.

### fi

`content/fi/units/fy9-koe/inquiry.json`, tehtävä

**NYT:**

> Valonsäde tulee ilmasta veden pintaan $40{,}0^\circ$:n tulokulmassa pinnan normaaliin nähden.

**UUSI:**

> Valonsäde tulee ilmasta veden pintaan $48{,}0^\circ$:n tulokulmassa pinnan normaaliin nähden.

`content/fi/units/fy9-koe/inquiry.json`, oikea vastaus

**NYT:**

> 28.9

**UUSI:**

> 34.0

`content/fi/units/fy9-koe/inquiry.json`, vihje

**NYT:**

> $\sin\beta = \dfrac{\sin 40{,}0^\circ}{1{,}33}$, ja kulma saadaan laskimen käänteisfunktiolla.

**UUSI:**

> $\sin\beta = \dfrac{\sin 48{,}0^\circ}{1{,}33}$, ja kulma saadaan laskimen käänteisfunktiolla.

`content/fi/units/fy9-koe/inquiry.json`, virhevastaus

**NYT:**

> 58.75

**UUSI:**

> 81.26

`content/fi/units/fy9-koe/inquiry.json`, virhevastaus

**NYT:**

> 30.08

**UUSI:**

> 36.09

`content/fi/units/fy9-koe/inquiry.json`, ratkaisu

**NYT:**

> **Annettu:** tulokulma $\alpha = 40{,}0^\circ$, ilman taitekerroin $n_1 = 1{,}00$, veden $n_2 = 1{,}33$
>
> **Kysytty:** taitekulma $\beta$ asteina normaaliin nähden
>
> **Periaate:** Valo hidastuu siirtyessään ilmasta veteen, joten se taittuu rajapinnassa normaalia kohti.

**UUSI:**

> **Annettu:** tulokulma $\alpha = 48{,}0^\circ$, ilman taitekerroin $n_1 = 1{,}00$, veden $n_2 = 1{,}33$
>
> **Kysytty:** taitekulma $\beta$ asteina normaaliin nähden
>
> **Periaate:** Valo hidastuu siirtyessään ilmasta veteen, joten se taittuu rajapinnassa normaalia kohti.

`content/fi/units/fy9-koe/inquiry.json`, ratkaisu

**NYT:**

> **Sijoitus:** $\sin\beta = \dfrac{1{,}00 \cdot \sin 40{,}0^\circ}{1{,}33} = \dfrac{0{,}64279}{1{,}33} = 0{,}48330$, joten $\beta = 28{,}901^\circ$
>
> **Vastaus:** $\beta \approx 28{,}9^\circ$, kolme merkitsevää numeroa kuten tulokulmassa ja taitekertoimessa.

**UUSI:**

> **Sijoitus:** $\sin\beta = \dfrac{1{,}00 \cdot \sin 48{,}0^\circ}{1{,}33} = \dfrac{0{,}74314}{1{,}33} = 0{,}55876$, joten $\beta = 33{,}970^\circ$
>
> **Vastaus:** $\beta \approx 34{,}0^\circ$, kolme merkitsevää numeroa kuten tulokulmassa ja taitekertoimessa.

### en

`content/en/units/fy9-koe/inquiry.json`, tehtävä

**NYT:**

> A ray of light comes from air to the surface of water at an angle of incidence of $40.0^\circ$ to the normal of the surface.

**UUSI:**

> A ray of light comes from air to the surface of water at an angle of incidence of $48.0^\circ$ to the normal of the surface.

`content/en/units/fy9-koe/inquiry.json`, oikea vastaus

**NYT:**

> 28.9

**UUSI:**

> 34.0

`content/en/units/fy9-koe/inquiry.json`, vihje

**NYT:**

> $\sin\beta = \dfrac{\sin 40.0^\circ}{1.33}$, and the angle comes from the inverse function on the calculator.

**UUSI:**

> $\sin\beta = \dfrac{\sin 48.0^\circ}{1.33}$, and the angle comes from the inverse function on the calculator.

`content/en/units/fy9-koe/inquiry.json`, virhevastaus

**NYT:**

> 58.75

**UUSI:**

> 81.26

`content/en/units/fy9-koe/inquiry.json`, virhevastaus

**NYT:**

> 30.08

**UUSI:**

> 36.09

`content/en/units/fy9-koe/inquiry.json`, ratkaisu

**NYT:**

> **Given:** angle of incidence $\alpha = 40.0^\circ$, refractive index of air $n_1 = 1.00$, of water $n_2 = 1.33$
>
> **Find:** the angle of refraction $\beta$ in degrees from the normal
>
> **Principle:** Light slows down when it passes from air into water, so it bends towards the normal at the boundary.

**UUSI:**

> **Given:** angle of incidence $\alpha = 48.0^\circ$, refractive index of air $n_1 = 1.00$, of water $n_2 = 1.33$
>
> **Find:** the angle of refraction $\beta$ in degrees from the normal
>
> **Principle:** Light slows down when it passes from air into water, so it bends towards the normal at the boundary.

`content/en/units/fy9-koe/inquiry.json`, ratkaisu

**NYT:**

> **Substitution:** $\sin\beta = \dfrac{1.00 \cdot \sin 40.0^\circ}{1.33} = \dfrac{0.64279}{1.33} = 0.48330$, so $\beta = 28.901^\circ$
>
> **Answer:** $\beta \approx 28.9^\circ$, three significant figures like the angle of incidence and the refractive index.

**UUSI:**

> **Substitution:** $\sin\beta = \dfrac{1.00 \cdot \sin 48.0^\circ}{1.33} = \dfrac{0.74314}{1.33} = 0.55876$, so $\beta = 33.970^\circ$
>
> **Answer:** $\beta \approx 34.0^\circ$, three significant figures like the angle of incidence and the refractive index.

### fi-easy (helppo suomi)

`content/fi-easy/units/fy9-koe/inquiry.json`, tehtävä

**NYT:**

> Tulokulma on $40{,}0^\circ$ pinnan normaaliin nähden.

**UUSI:**

> Tulokulma on $48{,}0^\circ$ pinnan normaaliin nähden.

`content/fi-easy/units/fy9-koe/inquiry.json`, oikea vastaus

**NYT:**

> 28.9

**UUSI:**

> 34.0

`content/fi-easy/units/fy9-koe/inquiry.json`, vihje

**NYT:**

> $\sin\beta = \dfrac{\sin 40{,}0^\circ}{1{,}33}$.

**UUSI:**

> $\sin\beta = \dfrac{\sin 48{,}0^\circ}{1{,}33}$.

`content/fi-easy/units/fy9-koe/inquiry.json`, virhevastaus

**NYT:**

> 58.75

**UUSI:**

> 81.26

`content/fi-easy/units/fy9-koe/inquiry.json`, virhevastaus

**NYT:**

> 30.08

**UUSI:**

> 36.09

`content/fi-easy/units/fy9-koe/inquiry.json`, ratkaisu

**NYT:**

> **Annettu:** tulokulma $\alpha = 40{,}0^\circ$, ilman taitekerroin $n_1 = 1{,}00$, veden taitekerroin $n_2 = 1{,}33$
>
> **Kysytty:** taitekulma $\beta$ asteina normaaliin nähden
>
> **Periaate:** Valo hidastuu, kun se siirtyy ilmasta veteen.

**UUSI:**

> **Annettu:** tulokulma $\alpha = 48{,}0^\circ$, ilman taitekerroin $n_1 = 1{,}00$, veden taitekerroin $n_2 = 1{,}33$
>
> **Kysytty:** taitekulma $\beta$ asteina normaaliin nähden
>
> **Periaate:** Valo hidastuu, kun se siirtyy ilmasta veteen.

`content/fi-easy/units/fy9-koe/inquiry.json`, ratkaisu

**NYT:**

> **Sijoitus:** $\sin\beta = \dfrac{1{,}00 \cdot \sin 40{,}0^\circ}{1{,}33} = \dfrac{0{,}64279}{1{,}33} = 0{,}48330$, joten $\beta = 28{,}901^\circ$
>
> **Vastaus:** $\beta \approx 28{,}9^\circ$.

**UUSI:**

> **Sijoitus:** $\sin\beta = \dfrac{1{,}00 \cdot \sin 48{,}0^\circ}{1{,}33} = \dfrac{0{,}74314}{1{,}33} = 0{,}55876$, joten $\beta = 33{,}970^\circ$
>
> **Vastaus:** $\beta \approx 34{,}0^\circ$.

## K3. Esimerkkikoe, opettajan ohje: mitä tallentuu (uusi, ei raportissa)

**Miksi:** Sama vanhentunut väite kuin kohdassa H3. Katselmoija löysi sen; sivu tallentaa vastaukset selaimeen.

### fi

`content/fi/units/fy9-koe/teacher.md`, rivi 15

**NYT:**

> - Sivu ei tallenna vastauksia mihinkään; tulokset näkee vain opiskelija itse.

**UUSI:**

> - Sivu ei lähetä vastauksia mihinkään. Se tallentaa ne vain opiskelijan omaan selaimeen, joten yhteiskäyttöisellä koneella seuraava käyttäjä voi nähdä ne.

### en

`content/en/units/fy9-koe/teacher.md`, rivi 15

**NYT:**

> - The page does not store answers anywhere; only the students themselves see their results.

**UUSI:**

> - The page does not send the answers anywhere. It saves them only in the student's own browser, so on a shared computer the next user may see them.

### fi-easy (helppo suomi)

`content/fi-easy/units/fy9-koe/teacher.md`, rivi 15

**NYT:**

> - Sivu ei tallenna vastauksia mihinkään; tulokset näkee vain opiskelija itse.

**UUSI:**

> - Sivu ei lähetä vastauksia mihinkään. Se tallentaa ne vain opiskelijan omaan selaimeen. Jos kone on yhteinen, seuraava käyttäjä voi nähdä ne.
