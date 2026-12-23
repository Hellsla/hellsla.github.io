# FY9:n rutiiniharjoitukset 101.4 (69.6e): suomenkieliset tekstit hyväksyttäviksi

Yhdeksän pohjaa, 25 varianttia; 7 varianttia on kuvallisia (28 %). Paikkamerkit `{{…}}` ovat arvottavia lukuja (`{{a}}` on vastaus, `{{sn}}` merkitsevien numeroiden määrä).
Kuvat ovat olemassa olevia FY9-kuvia, joissa ei ole lukuarvoja. Englannin- ja selkokieliset tekstit ovat tiedostoissa `content/en/FY9/rutiinit/` ja `content/fi-easy/FY9/rutiinit/`.
Kaappaukset (390 px, ratkaisu auki) kuvallisista varianteista ovat kansiossa `kaappaukset/`.

## Käytetyt kuvat

Varatun hiukkasen ratasäde: `kentta`; Varatun hiukkasen ratasäde: `nopeus`:

![](../../../assets/pics/fy9/fy9-magnetismi-valo-ympyra.webp)

Muuntaja: `u2`; Muuntaja: `u1`:

![](../../../assets/pics/fy9/fy9-magnetismi-valo-hero.webp)

Valo aineessa: `vedessa`:

![](../../../assets/pics/fy9/fy9-magnetismi-valo-rajakulma.webp)

Etäisyyslaki: `kauemmas`; Etäisyyslaki: `lahemmas`:

![](../../../assets/pics/fy9/fy9-moderni-pallo.webp)

## Voima virtajohtimeen (`fy9-r-johdinvoima`)

### `voima`

**Tilanteet**

- *koe*: Suora johdin on homogeenisessa magneettikentässä kohtisuorassa kenttää vastaan. Magneettivuon tiheys on ${{B}}\,\text{mT}$, virta ${{I}}\,\text{A}$ ja kentässä olevan osan pituus ${{l}}\,\text{cm}$.
- *tanko*: Vaakasuora metallitanko on kohtisuorassa homogeenista magneettikenttää vastaan, ja tangossa kulkee sähkövirta. Magneettivuon tiheys on ${{B}}\,\text{mT}$, virta ${{I}}\,\text{A}$ ja kentässä olevan osan pituus ${{l}}\,\text{cm}$.
- *moottori*: Sähkömoottorin käämin suora osa on kohtisuorassa homogeenista magneettikenttää vastaan. Magneettivuon tiheys on ${{B}}\,\text{mT}$, virta ${{I}}\,\text{A}$ ja kentässä olevan osan pituus ${{l}}\,\text{cm}$.

**Kysymys:** Laske johtimeen kohdistuva magneettinen voima yksikössä $\text{mN}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $B={{B}}\,\text{mT}$, $I={{I}}\,\text{A}$, $\ell={{l}}\,\text{cm}$. Kysytty: voima $F_\text{M}$ yksikössä $\text{mN}$.
2. **Periaate.** Magneettikenttä kohdistaa virtajohtimeen voiman. Kun johdin on kohtisuorassa kenttää vastaan, voima on $F_\text{M}=I\ell B$, ja sen suunta on kohtisuorassa sekä virtaa että kenttää vastaan.
3. **Kaava.** $F_\text{M}=I\ell B$
4. **Muunnokset.** $B={{B}}\cdot10^{-3}\,\text{T}$ ja $\ell={{l}}\cdot10^{-2}\,\text{m}$.
5. **Sijoitus.** $F_\text{M}={ {{I}}\,\text{A} }\cdot{ {{l}}\cdot10^{-2}\,\text{m} }\cdot{ {{B}}\cdot10^{-3}\,\text{T} }$
6. **Vastaus.** $F_\text{M}={{a}}\,\text{mN}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: $\text{A}\cdot\text{m}\cdot\text{T}=\text{N}$. Koululaboratorion kentässä johtimeen kohdistuva voima on pieni, alle $1\,\text{N}$.

### `virta`

**Tilanteet**

- *koe*: Suora johdin on homogeenisessa magneettikentässä kohtisuorassa kenttää vastaan. Johtimen kentässä olevaan osaan kohdistuva magneettinen voima on ${{F}}\,\text{mN}$. Magneettivuon tiheys on ${{B}}\,\text{mT}$ ja kentässä olevan osan pituus ${{l}}\,\text{cm}$.
- *tanko*: Vaakasuora metallitanko on kohtisuorassa homogeenista magneettikenttää vastaan, ja tangossa kulkee sähkövirta. Johtimen kentässä olevaan osaan kohdistuva magneettinen voima on ${{F}}\,\text{mN}$. Magneettivuon tiheys on ${{B}}\,\text{mT}$ ja kentässä olevan osan pituus ${{l}}\,\text{cm}$.
- *moottori*: Sähkömoottorin käämin suora osa on kohtisuorassa homogeenista magneettikenttää vastaan. Johtimen kentässä olevaan osaan kohdistuva magneettinen voima on ${{F}}\,\text{mN}$. Magneettivuon tiheys on ${{B}}\,\text{mT}$ ja kentässä olevan osan pituus ${{l}}\,\text{cm}$.

**Kysymys:** Laske johtimessa kulkeva virta yksikössä $\text{A}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $F_\text{M}={{F}}\,\text{mN}$, $B={{B}}\,\text{mT}$, $\ell={{l}}\,\text{cm}$. Kysytty: virta $I$ yksikössä $\text{A}$.
2. **Periaate.** Magneettikenttä kohdistaa virtajohtimeen voiman. Kun johdin on kohtisuorassa kenttää vastaan, voima on $F_\text{M}=I\ell B$, ja sen suunta on kohtisuorassa sekä virtaa että kenttää vastaan.
3. **Kaava.** $F_\text{M}=I\ell B\ \Rightarrow\ I=\dfrac{F_\text{M}}{\ell B}$
4. **Muunnokset.** $F_\text{M}={{F}}\cdot10^{-3}\,\text{N}$, $B={{B}}\cdot10^{-3}\,\text{T}$ ja $\ell={{l}}\cdot10^{-2}\,\text{m}$.
5. **Sijoitus.** $I=\dfrac{ {{F}}\cdot10^{-3}\,\text{N} }{ {{l}}\cdot10^{-2}\,\text{m}\cdot{{B}}\cdot10^{-3}\,\text{T} }$
6. **Vastaus.** $I={{a}}\,\text{A}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: ${{a}}\,\text{A}$ on tällaiselle johtimelle tavallinen virta, ja voima kasvaa suoraan verrannollisena virtaan.

### `pituus`

**Tilanteet**

- *koe*: Suora johdin on homogeenisessa magneettikentässä kohtisuorassa kenttää vastaan. Johtimen kentässä olevaan osaan kohdistuva magneettinen voima on ${{F}}\,\text{mN}$. Magneettivuon tiheys on ${{B}}\,\text{mT}$ ja virta ${{I}}\,\text{A}$.
- *tanko*: Vaakasuora metallitanko on kohtisuorassa homogeenista magneettikenttää vastaan, ja tangossa kulkee sähkövirta. Johtimen kentässä olevaan osaan kohdistuva magneettinen voima on ${{F}}\,\text{mN}$. Magneettivuon tiheys on ${{B}}\,\text{mT}$ ja virta ${{I}}\,\text{A}$.
- *moottori*: Sähkömoottorin käämin suora osa on kohtisuorassa homogeenista magneettikenttää vastaan. Johtimen kentässä olevaan osaan kohdistuva magneettinen voima on ${{F}}\,\text{mN}$. Magneettivuon tiheys on ${{B}}\,\text{mT}$ ja virta ${{I}}\,\text{A}$.

**Kysymys:** Laske kentässä olevan johtimen osan pituus yksikössä $\text{cm}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $F_\text{M}={{F}}\,\text{mN}$, $B={{B}}\,\text{mT}$, $I={{I}}\,\text{A}$. Kysytty: pituus $\ell$ yksikössä $\text{cm}$.
2. **Periaate.** Magneettikenttä kohdistaa virtajohtimeen voiman. Kun johdin on kohtisuorassa kenttää vastaan, voima on $F_\text{M}=I\ell B$, ja sen suunta on kohtisuorassa sekä virtaa että kenttää vastaan.
3. **Kaava.** $F_\text{M}=I\ell B\ \Rightarrow\ \ell=\dfrac{F_\text{M}}{IB}$
4. **Muunnokset.** $F_\text{M}={{F}}\cdot10^{-3}\,\text{N}$ ja $B={{B}}\cdot10^{-3}\,\text{T}$. Tulos saadaan metreinä ja muunnetaan senttimetreiksi.
5. **Sijoitus.** $\ell=\dfrac{ {{F}}\cdot10^{-3}\,\text{N} }{ {{I}}\,\text{A}\cdot{{B}}\cdot10^{-3}\,\text{T} }$
6. **Vastaus.** $\ell={{a}}\,\text{cm}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: ${{a}}\,\text{cm}$ on tällaiselle johtimelle sopiva pituus, ja $\text{N}/(\text{A}\cdot\text{T})=\text{m}$.

**Virhepalautteet**

- `voima-cm`: Pituus on vielä senttimetreinä. Kaavassa $F_\text{M}=I\ell B$ pituuden pitää olla metreinä: $1\,\text{cm}=0{,}01\,\text{m}$.
- `voima-mt`: Magneettivuon tiheys on vielä milliteslalukuna. Muunna se tesloiksi: $1\,\text{mT}=0{,}001\,\text{T}$.
- `virta-cm`: Pituus on vielä senttimetreinä. Muunna se metreiksi ennen sijoitusta: $1\,\text{cm}=0{,}01\,\text{m}$.
- `virta-mn`: Voima on vielä millinewtoneina. Muunna se newtoneiksi: $1\,\text{mN}=0{,}001\,\text{N}$.
- `pituus-m`: Tulos on vielä metreinä. Kysytty yksikkö on senttimetri: $1\,\text{m}=100\,\text{cm}$.
- `pituus-mn`: Voima on vielä millinewtoneina. Muunna se newtoneiksi: $1\,\text{mN}=0{,}001\,\text{N}$.

## Varatun hiukkasen ratasäde (`fy9-r-ratasade`)

### `kentta`

**Tilanteet**

- *protoni*: Protoni liikkuu tyhjiössä homogeenisessa magneettikentässä kohtisuoraan kenttää vastaan. Kenttä osoittaa kuvan tasoon sisään, ja hiukkasen rata on ympyrä. Kun magneettivuon tiheys on ${{b1}}\,\text{mT}$, radan säde on ${{r1}}\,\text{cm}$. Sama hiukkanen lähetetään samalla nopeudella kenttään, jonka magneettivuon tiheys on ${{b2}}\,\text{mT}$.
- *ioni*: Positiivinen ioni liikkuu tyhjiössä homogeenisessa magneettikentässä kohtisuoraan kenttää vastaan. Kenttä osoittaa kuvan tasoon sisään, ja hiukkasen rata on ympyrä. Kun magneettivuon tiheys on ${{b1}}\,\text{mT}$, radan säde on ${{r1}}\,\text{cm}$. Sama hiukkanen lähetetään samalla nopeudella kenttään, jonka magneettivuon tiheys on ${{b2}}\,\text{mT}$.
- *alfa*: Alfahiukkanen liikkuu tyhjiössä homogeenisessa magneettikentässä kohtisuoraan kenttää vastaan. Kenttä osoittaa kuvan tasoon sisään, ja hiukkasen rata on ympyrä. Kun magneettivuon tiheys on ${{b1}}\,\text{mT}$, radan säde on ${{r1}}\,\text{cm}$. Sama hiukkanen lähetetään samalla nopeudella kenttään, jonka magneettivuon tiheys on ${{b2}}\,\text{mT}$.

**Kysymys:** Laske uuden radan säde yksikössä $\text{cm}$.

**Kuvan vaihtoehtoteksti:** Positiivinen hiukkanen neljässä kohdassa ympyrärataa. Magneettikenttä osoittaa kuvan tasoon sisään, nopeus on radan tangentin suuntainen ja voima osoittaa kohti keskipistettä.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $r_1={{r1}}\,\text{cm}$, $B_1={{b1}}\,\text{mT}$, $B_2={{b2}}\,\text{mT}$. Kysytty: uusi säde $r_2$.
2. **Periaate.** Magneettinen voima $F_\text{M}=QvB$ on kohtisuorassa nopeutta vastaan, joten se antaa hiukkaselle normaalikiihtyvyyden: $QvB=\dfrac{mv^2}{r}$. Tästä $r=\dfrac{mv}{QB}$.
3. **Kaava.** Massa, varaus ja nopeus pysyvät samoina, joten tulo $rB$ on vakio: $r_2B_2=r_1B_1\ \Rightarrow\ r_2=r_1\dfrac{B_1}{B_2}$
4. **Muunnokset.** Ei tarvita: kenttien yksiköt supistuvat, ja säde saadaan senttimetreinä.
5. **Sijoitus.** $r_2={{r1}}\,\text{cm}\cdot\dfrac{ {{b1}}\,\text{mT} }{ {{b2}}\,\text{mT} }$
6. **Vastaus.** $r_2={{a}}\,\text{cm}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: voimakkaampi kenttä taivuttaa rataa enemmän, joten säde pienenee, kun $B$ kasvaa.

### `nopeus`

**Tilanteet**

- *protoni*: Protoni liikkuu tyhjiössä homogeenisessa magneettikentässä kohtisuoraan kenttää vastaan. Kenttä osoittaa kuvan tasoon sisään, ja hiukkasen rata on ympyrä. Kun hiukkasen nopeus on ${{v1}}\,\text{km/s}$, radan säde on ${{r1}}\,\text{cm}$. Sama hiukkanen lähetetään samaan kenttään nopeudella ${{v2}}\,\text{km/s}$.
- *ioni*: Positiivinen ioni liikkuu tyhjiössä homogeenisessa magneettikentässä kohtisuoraan kenttää vastaan. Kenttä osoittaa kuvan tasoon sisään, ja hiukkasen rata on ympyrä. Kun hiukkasen nopeus on ${{v1}}\,\text{km/s}$, radan säde on ${{r1}}\,\text{cm}$. Sama hiukkanen lähetetään samaan kenttään nopeudella ${{v2}}\,\text{km/s}$.
- *alfa*: Alfahiukkanen liikkuu tyhjiössä homogeenisessa magneettikentässä kohtisuoraan kenttää vastaan. Kenttä osoittaa kuvan tasoon sisään, ja hiukkasen rata on ympyrä. Kun hiukkasen nopeus on ${{v1}}\,\text{km/s}$, radan säde on ${{r1}}\,\text{cm}$. Sama hiukkanen lähetetään samaan kenttään nopeudella ${{v2}}\,\text{km/s}$.

**Kysymys:** Laske uuden radan säde yksikössä $\text{cm}$.

**Kuvan vaihtoehtoteksti:** Positiivinen hiukkanen neljässä kohdassa ympyrärataa. Magneettikenttä osoittaa kuvan tasoon sisään, nopeus on radan tangentin suuntainen ja voima osoittaa kohti keskipistettä.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $r_1={{r1}}\,\text{cm}$, $v_1={{v1}}\,\text{km/s}$, $v_2={{v2}}\,\text{km/s}$. Kysytty: uusi säde $r_2$.
2. **Periaate.** Magneettinen voima $F_\text{M}=QvB$ on kohtisuorassa nopeutta vastaan, joten se antaa hiukkaselle normaalikiihtyvyyden: $QvB=\dfrac{mv^2}{r}$. Tästä $r=\dfrac{mv}{QB}$.
3. **Kaava.** Massa, varaus ja kenttä pysyvät samoina, joten säde on suoraan verrannollinen nopeuteen: $\dfrac{r_2}{r_1}=\dfrac{v_2}{v_1}\ \Rightarrow\ r_2=r_1\dfrac{v_2}{v_1}$
4. **Muunnokset.** Ei tarvita: nopeuksien yksiköt supistuvat, ja säde saadaan senttimetreinä.
5. **Sijoitus.** $r_2={{r1}}\,\text{cm}\cdot\dfrac{ {{v2}}\,\text{km/s} }{ {{v1}}\,\text{km/s} }$
6. **Vastaus.** $r_2={{a}}\,\text{cm}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: nopeampaa hiukkasta on vaikeampi kääntää, joten säde kasvaa, kun nopeus kasvaa.

**Virhepalautteet**

- `kentta-kaanteinen`: Suhde on väärin päin. Kun hiukkanen ja nopeus pysyvät samoina, säde on kääntäen verrannollinen magneettivuon tiheyteen: $r=\dfrac{mv}{QB}$.
- `kentta-ennallaan`: Säde ei pysy samana. Kentän voimakkuus vaikuttaa magneettiseen voimaan ja siten säteeseen: $r=\dfrac{mv}{QB}$.
- `nopeus-kaanteinen`: Suhde on väärin päin. Säde on suoraan verrannollinen nopeuteen: $r=\dfrac{mv}{QB}$.
- `nopeus-ennallaan`: Säde ei pysy samana, kun nopeus muuttuu: $r=\dfrac{mv}{QB}$.

## Induktiojännite (`fy9-r-induktiojannite`)

### `vuo`

**Tilanteet**

- *labra*: Laboratoriokokeessa käämissä on ${{N}}$ kierrosta. Jokaisen kierroksen läpi kulkeva magneettivuo muuttuu tasaisesti ${{dF}}\,\text{mWb}$ ajassa ${{dt}}\,\text{ms}$.
- *sensori*: Mittausanturin käämissä on ${{N}}$ kierrosta. Jokaisen kierroksen läpi kulkeva magneettivuo muuttuu tasaisesti ${{dF}}\,\text{mWb}$ ajassa ${{dt}}\,\text{ms}$.
- *generaattori*: Pienen generaattorin käämissä on ${{N}}$ kierrosta. Jokaisen kierroksen läpi kulkeva magneettivuo muuttuu tasaisesti ${{dF}}\,\text{mWb}$ ajassa ${{dt}}\,\text{ms}$.

**Kysymys:** Laske käämiin indusoituvan jännitteen suuruus yksikössä $\text{V}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $N={{N}}$, $\Delta\Phi={{dF}}\,\text{mWb}$, $\Delta t={{dt}}\,\text{ms}$. Kysytty: jännite $|e|$ yksikössä $\text{V}$.
2. **Periaate.** Induktiolain mukaan käämiin indusoituu jännite, kun sen läpi kulkeva magneettivuo muuttuu. Kierrokset ovat sarjassa, joten jännite on $N$ kertaa yhden kierroksen jännite.
3. **Kaava.** $|e|=N\dfrac{|\Delta\Phi|}{\Delta t}$
4. **Muunnokset.** $\Delta\Phi={{dF}}\cdot10^{-3}\,\text{Wb}$ ja $\Delta t={{dt}}\cdot10^{-3}\,\text{s}$.
5. **Sijoitus.** $|e|={{N}}\cdot\dfrac{ {{dF}}\cdot10^{-3}\,\text{Wb} }{ {{dt}}\cdot10^{-3}\,\text{s} }$
6. **Vastaus.** $|e|={{a}}\,\text{V}$. Kierrosluku on tarkka luku. Muissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: $\text{Wb/s}=\text{V}$, ja mitä nopeammin vuo muuttuu, sitä suurempi jännite.

### `kentta`

**Tilanteet**

- *labra*: Laboratoriokokeessa käämissä on ${{N}}$ kierrosta. Käämin poikkipinta-ala on ${{A}}\,\text{cm}^2$, ja kenttä on kohtisuorassa kierrosten tasoa vastaan. Magneettivuon tiheys muuttuu tasaisesti ${{dB}}\,\text{mT}$ ajassa ${{dt}}\,\text{ms}$.
- *sensori*: Mittausanturin käämissä on ${{N}}$ kierrosta. Käämin poikkipinta-ala on ${{A}}\,\text{cm}^2$, ja kenttä on kohtisuorassa kierrosten tasoa vastaan. Magneettivuon tiheys muuttuu tasaisesti ${{dB}}\,\text{mT}$ ajassa ${{dt}}\,\text{ms}$.
- *sahkomagneetti*: Sähkömagneetin vieressä olevassa käämissä on ${{N}}$ kierrosta. Käämin poikkipinta-ala on ${{A}}\,\text{cm}^2$, ja kenttä on kohtisuorassa kierrosten tasoa vastaan. Magneettivuon tiheys muuttuu tasaisesti ${{dB}}\,\text{mT}$ ajassa ${{dt}}\,\text{ms}$.

**Kysymys:** Laske käämiin indusoituvan jännitteen suuruus yksikössä $\text{V}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $N={{N}}$, $A={{A}}\,\text{cm}^2$, $\Delta B={{dB}}\,\text{mT}$, $\Delta t={{dt}}\,\text{ms}$. Kysytty: jännite $|e|$.
2. **Periaate.** Induktiolain mukaan käämiin indusoituu jännite, kun sen läpi kulkeva magneettivuo muuttuu. Kierrokset ovat sarjassa, joten jännite on $N$ kertaa yhden kierroksen jännite. Kohtisuorassa kentässä $\Phi=BA$, ja $A$ ei muutu, joten $\Delta\Phi=A\,\Delta B$.
3. **Kaava.** $|e|=N\dfrac{|\Delta\Phi|}{\Delta t}=\dfrac{NA\,\Delta B}{\Delta t}$
4. **Muunnokset.** $A={{A}}\cdot10^{-4}\,\text{m}^2$, $\Delta B={{dB}}\cdot10^{-3}\,\text{T}$ ja $\Delta t={{dt}}\cdot10^{-3}\,\text{s}$. Yhdessä $\text{cm}^2\cdot\text{mT}=10^{-4}\cdot10^{-3}\,\text{m}^2\cdot\text{T}=10^{-7}\,\text{T}\cdot\text{m}^2$.
5. **Sijoitus.** $|e|=\dfrac{ {{N}}\cdot{{A}}\cdot{{dB}}\cdot10^{-7}\,\text{T}\cdot\text{m}^2 }{ {{dt}}\cdot10^{-3}\,\text{s} }$
6. **Vastaus.** $|e|={{a}}\,\text{V}$. Kierrosluku on tarkka luku. Muissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: $\text{T}\cdot\text{m}^2/\text{s}=\text{V}$, ja suurempi käämi tai nopeampi muutos antaa suuremman jännitteen.

### `aika`

**Tilanteet**

- *labra*: Laboratoriokokeessa käämissä on ${{N}}$ kierrosta. Jokaisen kierroksen läpi kulkeva magneettivuo muuttuu tasaisesti ${{dF}}\,\text{mWb}$, ja käämiin indusoituu jännite, jonka suuruus on ${{U}}\,\text{V}$.
- *sensori*: Mittausanturin käämissä on ${{N}}$ kierrosta. Jokaisen kierroksen läpi kulkeva magneettivuo muuttuu tasaisesti ${{dF}}\,\text{mWb}$, ja käämiin indusoituu jännite, jonka suuruus on ${{U}}\,\text{V}$.
- *generaattori*: Pienen generaattorin käämissä on ${{N}}$ kierrosta. Jokaisen kierroksen läpi kulkeva magneettivuo muuttuu tasaisesti ${{dF}}\,\text{mWb}$, ja käämiin indusoituu jännite, jonka suuruus on ${{U}}\,\text{V}$.

**Kysymys:** Laske, kuinka kauan vuon muutos kestää, yksikössä $\text{ms}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $N={{N}}$, $\Delta\Phi={{dF}}\,\text{mWb}$, $|e|={{U}}\,\text{V}$. Kysytty: aika $\Delta t$ yksikössä $\text{ms}$.
2. **Periaate.** Induktiolain mukaan käämiin indusoituu jännite, kun sen läpi kulkeva magneettivuo muuttuu. Kierrokset ovat sarjassa, joten jännite on $N$ kertaa yhden kierroksen jännite.
3. **Kaava.** $|e|=N\dfrac{|\Delta\Phi|}{\Delta t}\ \Rightarrow\ \Delta t=\dfrac{N\,|\Delta\Phi|}{|e|}$
4. **Muunnokset.** $\Delta\Phi={{dF}}\cdot10^{-3}\,\text{Wb}$. Tulos saadaan sekunteina ja muunnetaan millisekunneiksi.
5. **Sijoitus.** $\Delta t=\dfrac{ {{N}}\cdot{{dF}}\cdot10^{-3}\,\text{Wb} }{ {{U}}\,\text{V} }$
6. **Vastaus.** $\Delta t={{a}}\,\text{ms}$. Kierrosluku on tarkka luku. Muissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: sama vuon muutos lyhyemmässä ajassa antaa suuremman jännitteen, ja $\text{Wb/V}=\text{s}$.

**Virhepalautteet**

- `vuo-mwb`: Vuon muutos on vielä millivebereinä. Muunna se vebereiksi: $1\,\text{mWb}=0{,}001\,\text{Wb}$.
- `vuo-ei-n`: Tulos on vain yhden kierroksen jännite. Kierrokset ovat sarjassa, joten jännite kerrotaan kierrosluvulla $N$.
- `kentta-cm2`: Pinta-ala on vielä neliösenttimetreinä. Muunna se: $1\,\text{cm}^2=10^{-4}\,\text{m}^2$.
- `kentta-cm2-sata`: Pinta-alan muunnoskerroin on väärä. Koska kyse on neliöstä, $1\,\text{cm}^2=10^{-4}\,\text{m}^2$, ei $10^{-2}\,\text{m}^2$.
- `kentta-mt`: Magneettivuon tiheys on vielä milliteslalukuna. Muunna: $1\,\text{mT}=0{,}001\,\text{T}$.
- `kentta-ei-n`: Tulos on vain yhden kierroksen jännite. Kerro se kierrosluvulla $N$.
- `aika-s`: Tulos on vielä sekunteina. Kysytty yksikkö on millisekunti: $1\,\text{s}=1000\,\text{ms}$.
- `aika-mwb`: Vuon muutos on vielä millivebereinä. Muunna se vebereiksi: $1\,\text{mWb}=0{,}001\,\text{Wb}$.

## Muuntaja (`fy9-r-muuntaja`)

### `u2`

**Tilanteet**

- *mokki*: Sähkö tulee järven toisella puolella olevalle mökille järvikaapelia pitkin. Talon viereisessä pienessä rakennuksessa on ideaalinen muuntaja. Sen ensiökäämissä on ${{n1}}$ kierrosta ja toisiokäämissä ${{n2}}$ kierrosta. Ensiökäämin vaihtojännite on ${{u1}}\,\text{kV}$.
- *talo*: Sähkö tulee vastarannan talolle järvikaapelia pitkin. Talon viereisessä pienessä rakennuksessa on ideaalinen muuntaja. Sen ensiökäämissä on ${{n1}}$ kierrosta ja toisiokäämissä ${{n2}}$ kierrosta. Ensiökäämin vaihtojännite on ${{u1}}\,\text{kV}$.
- *ranta*: Sähkö tulee järven rannalla olevalle punaiselle talolle järvikaapelia pitkin. Talon viereisessä pienessä rakennuksessa on ideaalinen muuntaja. Sen ensiökäämissä on ${{n1}}$ kierrosta ja toisiokäämissä ${{n2}}$ kierrosta. Ensiökäämin vaihtojännite on ${{u1}}\,\text{kV}$.

**Kysymys:** Laske toisiokäämin jännite yksikössä $\text{V}$.

**Kuvan vaihtoehtoteksti:** Voimajohto tulee pieneen muuntamorakennukseen, kaapeli kulkee järven pohjaa pitkin, ja vastarannalla on toinen pieni muuntamo punaisen talon vieressä.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $U_1={{u1}}\,\text{kV}$, $N_1={{n1}}$, $N_2={{n2}}$. Kysytty: $U_2$ yksikössä $\text{V}$.
2. **Periaate.** Ideaalisessa muuntajassa jännitteet ovat kierrosmäärien suhteessa: $\dfrac{U_2}{U_1}=\dfrac{N_2}{N_1}=\dfrac{I_1}{I_2}$. Muuntaja toimii vain vaihtojännitteellä.
3. **Kaava.** $\dfrac{U_2}{U_1}=\dfrac{N_2}{N_1}\ \Rightarrow\ U_2=U_1\dfrac{N_2}{N_1}$
4. **Muunnokset.** Ensiöjännite on kilovoltteina, mutta vastaus halutaan voltteina: $1\,\text{kV}=1000\,\text{V}$, joten $U_1={{u1}}\cdot1000\,\text{V}$.
5. **Sijoitus.** $U_2={{u1}}\cdot1000\,\text{V}\cdot\dfrac{ {{n2}} }{ {{n1}} }$
6. **Vastaus.** $U_2={{a}}\,\text{V}$. Lähtöarvoissa on vähimmillään {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Toisiokäämissä on paljon vähemmän kierroksia kuin ensiökäämissä, joten jännite laskee muutamaan sataan volttiin, kuten kotien sähköverkossa.

### `i2`

**Tilanteet**

- *halogeeni*: Halogeenilamppu saa vaihtovirran ideaalisesta muuntajasta. Ensiökäämissä on ${{n1}}$ kierrosta ja toisiokäämissä ${{n2}}$ kierrosta. Ensiökäämin virta on ${{i1}}\,\text{A}$.
- *pienoisrata*: Pienoisrautatie saa vaihtovirran ideaalisesta muuntajasta. Ensiökäämissä on ${{n1}}$ kierrosta ja toisiokäämissä ${{n2}}$ kierrosta. Ensiökäämin virta on ${{i1}}\,\text{A}$.
- *ovikello*: Ovikello saa vaihtovirran ideaalisesta muuntajasta. Ensiökäämissä on ${{n1}}$ kierrosta ja toisiokäämissä ${{n2}}$ kierrosta. Ensiökäämin virta on ${{i1}}\,\text{A}$.

**Kysymys:** Laske toisiokäämin virta yksikössä $\text{A}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $I_1={{i1}}\,\text{A}$, $N_1={{n1}}$, $N_2={{n2}}$. Kysytty: $I_2$ yksikössä $\text{A}$.
2. **Periaate.** Ideaalisessa muuntajassa teho säilyy. Virrat ovat kääntäen verrannollisia kierrosmääriin: $\dfrac{I_1}{I_2}=\dfrac{N_2}{N_1}$.
3. **Kaava.** $\dfrac{I_1}{I_2}=\dfrac{N_2}{N_1}\ \Rightarrow\ I_2=I_1\dfrac{N_1}{N_2}$
4. **Muunnokset.** Ei tarvita: virta on ampeereina, ja kierrosmäärillä ei ole yksikköä.
5. **Sijoitus.** $I_2={{i1}}\,\text{A}\cdot\dfrac{ {{n1}} }{ {{n2}} }$
6. **Vastaus.** $I_2={{a}}\,\text{A}$. Lähtöarvoissa on vähimmillään {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Toisiokäämissä on vähemmän kierroksia, joten jännite pienenee ja virta kasvaa: $I_2$ on suurempi kuin $I_1$.

### `u1`

**Tilanteet**

- *mokki*: Sähkö tulee järven toisella puolella olevalle mökille järvikaapelia pitkin. Talon viereisessä pienessä rakennuksessa on ideaalinen muuntaja. Sen ensiökäämissä on ${{n1}}$ kierrosta ja toisiokäämissä ${{n2}}$ kierrosta. Toisiokäämin vaihtojännite on ${{u2}}\,\text{V}$.
- *talo*: Sähkö tulee vastarannan talolle järvikaapelia pitkin. Talon viereisessä pienessä rakennuksessa on ideaalinen muuntaja. Sen ensiökäämissä on ${{n1}}$ kierrosta ja toisiokäämissä ${{n2}}$ kierrosta. Toisiokäämin vaihtojännite on ${{u2}}\,\text{V}$.
- *ranta*: Sähkö tulee järven rannalla olevalle punaiselle talolle järvikaapelia pitkin. Talon viereisessä pienessä rakennuksessa on ideaalinen muuntaja. Sen ensiökäämissä on ${{n1}}$ kierrosta ja toisiokäämissä ${{n2}}$ kierrosta. Toisiokäämin vaihtojännite on ${{u2}}\,\text{V}$.

**Kysymys:** Laske ensiökäämin jännite yksikössä $\text{kV}$.

**Kuvan vaihtoehtoteksti:** Voimajohto tulee pieneen muuntamorakennukseen, kaapeli kulkee järven pohjaa pitkin, ja vastarannalla on toinen pieni muuntamo punaisen talon vieressä.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $U_2={{u2}}\,\text{V}$, $N_1={{n1}}$, $N_2={{n2}}$. Kysytty: $U_1$ yksikössä $\text{kV}$.
2. **Periaate.** Ideaalisessa muuntajassa jännitteet ovat kierrosmäärien suhteessa: $\dfrac{U_2}{U_1}=\dfrac{N_2}{N_1}=\dfrac{I_1}{I_2}$. Muuntaja toimii vain vaihtojännitteellä.
3. **Kaava.** $\dfrac{U_2}{U_1}=\dfrac{N_2}{N_1}\ \Rightarrow\ U_1=U_2\dfrac{N_1}{N_2}$
4. **Muunnokset.** Vastaus halutaan kilovoltteina: $1\,\text{kV}=1000\,\text{V}$, joten $1\,\text{V}=0{,}001\,\text{kV}$.
5. **Sijoitus.** $U_1={{u2}}\cdot0{,}001\,\text{kV}\cdot\dfrac{ {{n1}} }{ {{n2}} }$
6. **Vastaus.** $U_1={{a}}\,\text{kV}$. Lähtöarvoissa on vähimmillään {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Ensiökäämissä on paljon enemmän kierroksia kuin toisiokäämissä, joten ensiöjännite on paljon suurempi. Noin $20\,\text{kV}$ on tyypillinen jakeluverkon jännite.

**Virhepalautteet**

- `u2-ei-muunnosta`: Ensiöjännite on kilovoltteina. Muunna se voltteiksi ennen sijoitusta: $1\,\text{kV}=1000\,\text{V}$.
- `u2-kaanteinen`: Kierrosten suhde on väärin päin. Jännitteiden suhde on $U_2/U_1=N_2/N_1$, joten vähempikierroksisessa käämissä jännite on pienempi.
- `i2-kaanteinen`: Suhde on väärin päin. Virrat ovat kääntäen verrannollisia kierrosmääriin: $I_1/I_2=N_2/N_1$.
- `i2-pelkka-suhde`: Tulos on pelkkä kierrosten suhde. Kerro ensiövirta tällä suhteella.
- `u1-ei-muunnosta`: Tulos on vielä voltteina. Muunna se kilovolteiksi: $1\,\text{V}=0{,}001\,\text{kV}$.
- `u1-kaanteinen`: Kierrosten suhde on väärin päin. Jännitteiden suhde on $U_2/U_1=N_2/N_1$, joten suurempikierroksisessa käämissä jännite on suurempi.

## Valon taajuus ja aallonpituus (`fy9-r-valon-taajuus`)

### `taajuus`

**Tilanteet**

- *laser*: Punainen laserosoitin lähettää valoa, jonka aallonpituus tyhjiössä on ${{lam}}\,\text{nm}$. Valon nopeus tyhjiössä on $c=2{,}998\cdot10^{8}\,\text{m/s}$.
- *vihrea*: Vihreä ledi lähettää valoa, jonka aallonpituus tyhjiössä on ${{lam}}\,\text{nm}$. Valon nopeus tyhjiössä on $c=2{,}998\cdot10^{8}\,\text{m/s}$.
- *sininen*: Sininen ledi lähettää valoa, jonka aallonpituus tyhjiössä on ${{lam}}\,\text{nm}$. Valon nopeus tyhjiössä on $c=2{,}998\cdot10^{8}\,\text{m/s}$.
- *infrapuna*: Kaukosäätimen infrapunaledi lähettää valoa, jonka aallonpituus tyhjiössä on ${{lam}}\,\text{nm}$. Valon nopeus tyhjiössä on $c=2{,}998\cdot10^{8}\,\text{m/s}$.

**Kysymys:** Laske valon taajuus yksikössä $\text{THz}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $\lambda={{lam}}\,\text{nm}$, $c=2{,}998\cdot10^{8}\,\text{m/s}$. Kysytty: taajuus $f$ yksikössä $\text{THz}$.
2. **Periaate.** Valo on sähkömagneettinen aalto, jonka nopeus, taajuus ja aallonpituus liittyvät toisiinsa: $c=f\lambda$.
3. **Kaava.** $c=f\lambda\ \Rightarrow\ f=\dfrac{c}{\lambda}$
4. **Muunnokset.** $1\,\text{nm}=10^{-9}\,\text{m}$ ja $1\,\text{THz}=10^{12}\,\text{Hz}$.
5. **Sijoitus.** $f=\dfrac{2{,}998\cdot10^{8}\,\text{m/s}}{ {{lam}}\cdot10^{-9}\,\text{m} }$
6. **Vastaus.** $f={{a}}\,\text{THz}$. Annetuissa mitatuissa arvoissa on vähimmillään {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Näkyvän ja lähi-infrapunavalon taajuus on muutama sata terahertsiä. Lyhyempi aallonpituus antaa suuremman taajuuden.

### `aallonpituus`

**Tilanteet**

- *laser*: Punainen laserosoitin lähettää valoa, jonka taajuus on ${{f}}\,\text{THz}$. Valon nopeus tyhjiössä on $c=2{,}998\cdot10^{8}\,\text{m/s}$.
- *vihrea*: Vihreä ledi lähettää valoa, jonka taajuus on ${{f}}\,\text{THz}$. Valon nopeus tyhjiössä on $c=2{,}998\cdot10^{8}\,\text{m/s}$.
- *sininen*: Sininen ledi lähettää valoa, jonka taajuus on ${{f}}\,\text{THz}$. Valon nopeus tyhjiössä on $c=2{,}998\cdot10^{8}\,\text{m/s}$.
- *infrapuna*: Kaukosäätimen infrapunaledi lähettää valoa, jonka taajuus on ${{f}}\,\text{THz}$. Valon nopeus tyhjiössä on $c=2{,}998\cdot10^{8}\,\text{m/s}$.

**Kysymys:** Laske valon aallonpituus yksikössä $\text{nm}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $f={{f}}\,\text{THz}$, $c=2{,}998\cdot10^{8}\,\text{m/s}$. Kysytty: aallonpituus $\lambda$ yksikössä $\text{nm}$.
2. **Periaate.** Valo on sähkömagneettinen aalto, jonka nopeus, taajuus ja aallonpituus liittyvät toisiinsa: $c=f\lambda$.
3. **Kaava.** $c=f\lambda\ \Rightarrow\ \lambda=\dfrac{c}{f}$
4. **Muunnokset.** $1\,\text{THz}=10^{12}\,\text{Hz}$ ja $1\,\text{m}=10^{9}\,\text{nm}$.
5. **Sijoitus.** $\lambda=\dfrac{2{,}998\cdot10^{8}\,\text{m/s}}{ {{f}}\cdot10^{12}\,\text{Hz} }$
6. **Vastaus.** $\lambda={{a}}\,\text{nm}$. Annetuissa mitatuissa arvoissa on vähimmillään {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Aallonpituus on muutama sata nanometriä, kuten näkyvällä ja lähi-infrapunavalolla pitää olla.

**Virhepalautteet**

- `f-ei-thz`: Tulos on hertseinä. Muunna se terahertseiksi: $1\,\text{THz}=10^{12}\,\text{Hz}$.
- `f-ei-nm`: Aallonpituus on nanometreinä. Muunna se metreiksi: $1\,\text{nm}=10^{-9}\,\text{m}$.
- `f-tulo`: Nopeus ja aallonpituus on kerrottu keskenään. Ratkaise yhtälöstä $c=f\lambda$ taajuus: $f=c/\lambda$.
- `l-ei-thz`: Taajuus on vielä terahertseinä. Muunna se hertseiksi: $1\,\text{THz}=10^{12}\,\text{Hz}$.
- `l-ei-nm`: Tulos on metreinä. Muunna se nanometreiksi: $1\,\text{m}=10^{9}\,\text{nm}$.

## Valo aineessa (`fy9-r-valo-aineessa`)

### `vedessa`

**Tilanteet**

- *allas*: Punainen lamppu on uima-altaan pohjassa. Sen valon aallonpituus tyhjiössä on ${{lam0}}\,\text{nm}$, ja veden taitekerroin on ${{n}}$.
- *jarvi*: Punainen lamppu on järven pohjassa. Sen valon aallonpituus tyhjiössä on ${{lam0}}\,\text{nm}$, ja veden taitekerroin on ${{n}}$.
- *meri*: Punainen lamppu on meressä veden alla. Sen valon aallonpituus tyhjiössä on ${{lam0}}\,\text{nm}$, ja veden taitekerroin on ${{n}}$.

**Kysymys:** Laske valon aallonpituus vedessä yksikössä $\text{nm}$.

**Kuvan vaihtoehtoteksti:** Vedenalainen lamppu lähettää punaisia säteitä kohti veden pintaa. Yksi säde taittuu pinnan suuntaiseksi ja toinen heijastuu kokonaan takaisin veteen.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $\lambda_0={{lam0}}\,\text{nm}$, $n={{n}}$. Kysytty: aallonpituus $\lambda$ vedessä yksikössä $\text{nm}$.
2. **Periaate.** Aineessa valo etenee hitaammin, $v=c/n$, mutta taajuus säilyy. Siksi aallonpituus lyhenee.
3. **Kaava.** $\lambda=\dfrac{v}{f}=\dfrac{c}{nf}$, ja taajuus $f$ on sama kuin tyhjiössä, jossa $\lambda_0=\dfrac{c}{f}$. Siksi $\lambda=\dfrac{\lambda_0}{n}$
4. **Muunnokset.** Ei tarvita: aallonpituus pysyy nanometreinä, ja taitekertoimella ei ole yksikköä.
5. **Sijoitus.** $\lambda=\dfrac{ {{lam0}}\,\text{nm} }{ {{n}} }$
6. **Vastaus.** $\lambda={{a}}\,\text{nm}$. Annetuissa mitatuissa arvoissa on vähimmillään {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Taitekerroin on suurempi kuin yksi, joten aallonpituus vedessä on lyhyempi kuin tyhjiössä.

### `kuituaika`

**Tilanteet**

- *kaupunki*: Valosignaali kulkee kahden rakennuksen välillä kaupungissa valokuidussa, jonka pituus on ${{L}}\,\text{km}$. Kuidun ytimen taitekerroin on ${{n}}$. Valon nopeus tyhjiössä on $c=2{,}998\cdot10^{8}\,\text{m/s}$.
- *seutu*: Valosignaali kulkee kahden paikkakunnan välillä valokuidussa, jonka pituus on ${{L}}\,\text{km}$. Kuidun ytimen taitekerroin on ${{n}}$. Valon nopeus tyhjiössä on $c=2{,}998\cdot10^{8}\,\text{m/s}$.
- *runko*: Valosignaali kulkee kaukoverkossa valokuidussa, jonka pituus on ${{L}}\,\text{km}$. Kuidun ytimen taitekerroin on ${{n}}$. Valon nopeus tyhjiössä on $c=2{,}998\cdot10^{8}\,\text{m/s}$.

**Kysymys:** Laske, kuinka kauan signaali kulkee kuidussa. Anna aika yksikössä $\text{µs}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $L={{L}}\,\text{km}$, $n={{n}}$, $c=2{,}998\cdot10^{8}\,\text{m/s}$. Kysytty: aika $t$ yksikössä $\text{µs}$.
2. **Periaate.** Valo etenee kuidussa nopeudella $v=c/n$. Tasaisella nopeudella aika on matka jaettuna nopeudella. Säteen heijastelu kuidun seinistä pidentää todellista matkaa hieman; sitä ei oteta huomioon.
3. **Kaava.** $t=\dfrac{L}{v}=\dfrac{nL}{c}$
4. **Muunnokset.** $1\,\text{km}=1000\,\text{m}$ ja $1\,\text{s}=10^{6}\,\text{µs}$.
5. **Sijoitus.** $t=\dfrac{ {{n}}\cdot{{L}}\cdot1000\,\text{m} }{2{,}998\cdot10^{8}\,\text{m/s}}$
6. **Vastaus.** $t={{a}}\,\text{µs}$. Annetuissa mitatuissa arvoissa on vähimmillään {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Valo kulkee yhden kilometrin kuitua noin $5\,\text{µs}$:ssa. Pituudella ${{L}}\,\text{km}$ aika on siis noin ${{L}}\cdot5\,\text{µs}$, mikä sopii vastaukseen.

**Virhepalautteet**

- `v-kerrottu`: Aallonpituus on kerrottu taitekertoimella. Vedessä valo on hitaampaa, joten aallonpituus lyhenee: $\lambda=\lambda_0/n$.
- `v-ei-muutu`: Tämä on aallonpituus tyhjiössä. Vedessä nopeus muuttuu ja samoin aallonpituus: $\lambda=\lambda_0/n$.
- `k-ei-n`: Käytit valon nopeutta tyhjiössä. Kuidussa nopeus on $v=c/n$.
- `k-jaettu-n`: Nopeus kuidussa on $v=c/n$, pienempi kuin $c$. Käytit nopeutta $v=cn$, joka on suurempi.
- `k-ei-km`: Pituus on kilometreinä. Muunna se metreiksi: $1\,\text{km}=1000\,\text{m}$.

## Puoliintumisaika (`fy9-r-puoliintumisaika`)

### `neljasosa`

**Tilanteet**

- *varasto*: Jätevarastossa on radioaktiivinen näyte. Näytteen isotoopin puoliintumisaika on ${{T}}\,\text{d}$.
- *tutkimus*: Tutkimuslaboratoriossa käytetään radioaktiivista näytettä. Näytteen isotoopin puoliintumisaika on ${{T}}\,\text{d}$.

**Kysymys:** Kuinka pitkän ajan kuluttua aktiivisuus on pienentynyt neljäsosaan alkuperäisestä? Anna vastaus yksikössä $\text{d}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $T_{1/2}={{T}}\,\text{d}$. Kysytty: aika $t$.
2. **Periaate.** Yhden puoliintumisajan aikana aktiivisuus puolittuu. Siksi $n$ puoliintumisajan jälkeen aktiivisuudesta on jäljellä $\left(\tfrac12\right)^n$.
3. **Kaava.** $\left(\tfrac12\right)^n=\tfrac1{4}$, joten $n=2$. Aika on $t=nT_{1/2}$.
4. **Muunnokset.** Ei tarvita: vastaus annetaan samassa aikayksikössä kuin annettu aika.
5. **Sijoitus.** $t=2\cdot{{T}}\,\text{d}$
6. **Vastaus.** $t={{a}}\,\text{d}$. Annetussa ajassa on 3 merkitsevää numeroa, joten vastauksessa on 3. Puoliintumisaikojen määrä on tarkka luku.
7. **Järkevyys.** Aktiivisuus puolittuu vaiheittain: $\tfrac1{2}, \tfrac1{4}$. Aika on pidempi kuin yksi puoliintumisaika ${{T}}\,\text{d}$.

### `kahdeksasosa`

**Tilanteet**

- *sairaala*: Sairaalassa potilaalle annetaan radioaktiivista merkkiainetta. Sen puoliintumisaika on ${{T}}\,\text{h}$. Tässä otetaan huomioon vain radioaktiivinen hajoaminen.
- *naytteenotto*: Radioaktiivisen näytteen puoliintumisaika on ${{T}}\,\text{h}$.

**Kysymys:** Kuinka pitkän ajan kuluttua aktiivisuus on pienentynyt kahdeksasosaan alkuperäisestä? Anna vastaus yksikössä $\text{h}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $T_{1/2}={{T}}\,\text{h}$. Kysytty: aika $t$.
2. **Periaate.** Yhden puoliintumisajan aikana aktiivisuus puolittuu. Siksi $n$ puoliintumisajan jälkeen aktiivisuudesta on jäljellä $\left(\tfrac12\right)^n$.
3. **Kaava.** $\left(\tfrac12\right)^n=\tfrac1{8}$, joten $n=3$. Aika on $t=nT_{1/2}$.
4. **Muunnokset.** Ei tarvita: vastaus annetaan samassa aikayksikössä kuin annettu aika.
5. **Sijoitus.** $t=3\cdot{{T}}\,\text{h}$
6. **Vastaus.** $t={{a}}\,\text{h}$. Annetussa ajassa on 3 merkitsevää numeroa, joten vastauksessa on 3. Puoliintumisaikojen määrä on tarkka luku.
7. **Järkevyys.** Aktiivisuus puolittuu vaiheittain: $\tfrac1{2}, \tfrac1{4}, \tfrac1{8}$. Aika on pidempi kuin yksi puoliintumisaika ${{T}}\,\text{h}$.

### `kuudestoistaosa`

**Tilanteet**

- *kuvantaminen*: Lääketieteellisessä kuvauksessa käytetään lyhytikäistä radioaktiivista ainetta. Sen puoliintumisaika on ${{T}}\,\text{min}$.
- *laboratorio*: Laboratoriossa valmistetaan näyte, jonka puoliintumisaika on ${{T}}\,\text{min}$.

**Kysymys:** Kuinka pitkän ajan kuluttua aktiivisuus on pienentynyt kuudestoistaosaan alkuperäisestä? Anna vastaus yksikössä $\text{min}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $T_{1/2}={{T}}\,\text{min}$. Kysytty: aika $t$.
2. **Periaate.** Yhden puoliintumisajan aikana aktiivisuus puolittuu. Siksi $n$ puoliintumisajan jälkeen aktiivisuudesta on jäljellä $\left(\tfrac12\right)^n$.
3. **Kaava.** $\left(\tfrac12\right)^n=\tfrac1{16}$, joten $n=4$. Aika on $t=nT_{1/2}$.
4. **Muunnokset.** Ei tarvita: vastaus annetaan samassa aikayksikössä kuin annettu aika.
5. **Sijoitus.** $t=4\cdot{{T}}\,\text{min}$
6. **Vastaus.** $t={{a}}\,\text{min}$. Annetussa ajassa on 3 merkitsevää numeroa, joten vastauksessa on 3. Puoliintumisaikojen määrä on tarkka luku.
7. **Järkevyys.** Aktiivisuus puolittuu vaiheittain: $\tfrac1{2}, \tfrac1{4}, \tfrac1{8}, \tfrac1{16}$. Aika on pidempi kuin yksi puoliintumisaika ${{T}}\,\text{min}$.

### `puoliintumisaika`

**Tilanteet**

- *varasto*: Jätevarastossa olevan näytteen aktiivisuus pienenee kahdeksasosaan alkuperäisestä ajassa ${{t}}\,\text{d}$.
- *tutkimus*: Tutkija mittaa näytteen aktiivisuutta. Aktiivisuus pienenee kahdeksasosaan alkuperäisestä ajassa ${{t}}\,\text{d}$.

**Kysymys:** Kuinka suuri näytteen puoliintumisaika on? Anna vastaus yksikössä $\text{d}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $t={{t}}\,\text{d}$. Kysytty: puoliintumisaika $T_{1/2}$.
2. **Periaate.** Yhden puoliintumisajan aikana aktiivisuus puolittuu. Siksi $n$ puoliintumisajan jälkeen aktiivisuudesta on jäljellä $\left(\tfrac12\right)^n$.
3. **Kaava.** $\left(\tfrac12\right)^n=\tfrac18$, joten $n=3$. Yhtälöstä $t=nT_{1/2}$ saadaan $T_{1/2}=\dfrac{t}{n}$.
4. **Muunnokset.** Ei tarvita: vastaus annetaan samassa aikayksikössä kuin annettu aika.
5. **Sijoitus.** $T_{1/2}=\dfrac{ {{t}}\,\text{d} }{3}$
6. **Vastaus.** $T_{1/2}={{a}}\,\text{d}$. Annetussa ajassa on 3 merkitsevää numeroa, joten vastauksessa on 3. Puoliintumisaikojen määrä on tarkka luku.
7. **Järkevyys.** Kolme puoliintumisaikaa on yhteensä $3\cdot{{a}}\,\text{d}\approx{{t}}\,\text{d}$.

**Virhepalautteet**

- `neljasosa-nimittaja`: Kerroit puoliintumisajan murtoluvun nimittäjällä. Puoliintumisaikojen määrä on eksponentti $n$ yhtälössä $\left(\tfrac12\right)^n=\tfrac1{4}$.
- `neljasosa-jaettu`: Jaoit puoliintumisajan. Jokainen puolitus vie yhden puoliintumisajan, joten ajat lasketaan yhteen: $t=nT_{1/2}$.
- `neljasosa-yksi-liikaa`: Laskit yhden puoliintumisajan liikaa. Alkutilanne ei ole puolitus: laske vain puolitukset, $1\to\tfrac12\to\tfrac14\to\dots$
- `kahdeksasosa-nimittaja`: Kerroit puoliintumisajan murtoluvun nimittäjällä. Puoliintumisaikojen määrä on eksponentti $n$ yhtälössä $\left(\tfrac12\right)^n=\tfrac1{8}$.
- `kahdeksasosa-jaettu`: Jaoit puoliintumisajan. Jokainen puolitus vie yhden puoliintumisajan, joten ajat lasketaan yhteen: $t=nT_{1/2}$.
- `kahdeksasosa-yksi-liikaa`: Laskit yhden puoliintumisajan liikaa. Alkutilanne ei ole puolitus: laske vain puolitukset, $1\to\tfrac12\to\tfrac14\to\dots$
- `kuudestoistaosa-nimittaja`: Kerroit puoliintumisajan murtoluvun nimittäjällä. Puoliintumisaikojen määrä on eksponentti $n$ yhtälössä $\left(\tfrac12\right)^n=\tfrac1{16}$.
- `kuudestoistaosa-jaettu`: Jaoit puoliintumisajan. Jokainen puolitus vie yhden puoliintumisajan, joten ajat lasketaan yhteen: $t=nT_{1/2}$.
- `kuudestoistaosa-yksi-liikaa`: Laskit yhden puoliintumisajan liikaa. Alkutilanne ei ole puolitus: laske vain puolitukset, $1\to\tfrac12\to\tfrac14\to\dots$
- `t-kerrottu`: Kerroit ajan. Annettuun aikaan mahtuu monta puoliintumisaikaa, joten yksi puoliintumisaika on lyhyempi kuin koko aika: $T_{1/2}=t/n$.
- `t-nimittaja`: Jaoit ajan murtoluvun nimittäjällä. Jakaja on puoliintumisaikojen määrä $n$, joka saadaan yhtälöstä $\left(\tfrac12\right)^n=\tfrac18$.
- `t-yksi-liikaa`: Laskit yhden puoliintumisajan liikaa. Alkutilanne ei ole puolitus: laske vain puolitukset, $1\to\tfrac12\to\dots$

## Puoliintumispaksuus (`fy9-r-puoliintumispaksuus`)

### `neljasosa`

**Tilanteet**

- *lyijy*: Lyijyssä gammasäteilyn puoliintumispaksuus on ${{dp}}\,\text{cm}$. Säteilyä vaimentaa lyijylevy.
- *betoni*: Betonissa gammasäteilyn puoliintumispaksuus on ${{dp}}\,\text{cm}$. Säteilyä vaimentaa betoniseinä.
- *vesi*: Vedessä gammasäteilyn puoliintumispaksuus on ${{dp}}\,\text{cm}$. Säteilyä vaimentaa vesikerros.

**Kysymys:** Kuinka paksu kerroksen on oltava, jotta säteilyn intensiteetti pienenee neljäsosaan? Anna vastaus yksikössä $\text{cm}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $d_{1/2}={{dp}}\,\text{cm}$. Kysytty: kerroksen paksuus $d$.
2. **Periaate.** Puoliintumispaksuuden vahvuinen kerros puolittaa gammasäteilyn intensiteetin. Siksi $n$ tällaisen kerroksen jälkeen jäljellä on $\left(\tfrac12\right)^n$.
3. **Kaava.** $\left(\tfrac12\right)^n=\tfrac1{4}$, joten $n=2$. Paksuus on $d=nd_{1/2}$.
4. **Muunnokset.** Ei tarvita: paksuudet ovat senttimetreinä.
5. **Sijoitus.** $d=2\cdot{{dp}}\,\text{cm}$
6. **Vastaus.** $d={{a}}\,\text{cm}$. Puoliintumispaksuudessa on 2 merkitsevää numeroa, joten vastauksessa on 2.
7. **Järkevyys.** Intensiteetti puolittuu vaiheittain: $\tfrac1{2}, \tfrac1{4}$. Kerros on paksumpi kuin yksi puoliintumispaksuus ${{dp}}\,\text{cm}$.

### `kahdeksasosa`

**Tilanteet**

- *lyijy*: Lyijyssä gammasäteilyn puoliintumispaksuus on ${{dp}}\,\text{cm}$. Säteilyä vaimentaa lyijylevy.
- *betoni*: Betonissa gammasäteilyn puoliintumispaksuus on ${{dp}}\,\text{cm}$. Säteilyä vaimentaa betoniseinä.
- *vesi*: Vedessä gammasäteilyn puoliintumispaksuus on ${{dp}}\,\text{cm}$. Säteilyä vaimentaa vesikerros.

**Kysymys:** Kuinka paksu kerroksen on oltava, jotta säteilyn intensiteetti pienenee kahdeksasosaan? Anna vastaus yksikössä $\text{cm}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $d_{1/2}={{dp}}\,\text{cm}$. Kysytty: kerroksen paksuus $d$.
2. **Periaate.** Puoliintumispaksuuden vahvuinen kerros puolittaa gammasäteilyn intensiteetin. Siksi $n$ tällaisen kerroksen jälkeen jäljellä on $\left(\tfrac12\right)^n$.
3. **Kaava.** $\left(\tfrac12\right)^n=\tfrac1{8}$, joten $n=3$. Paksuus on $d=nd_{1/2}$.
4. **Muunnokset.** Ei tarvita: paksuudet ovat senttimetreinä.
5. **Sijoitus.** $d=3\cdot{{dp}}\,\text{cm}$
6. **Vastaus.** $d={{a}}\,\text{cm}$. Puoliintumispaksuudessa on 2 merkitsevää numeroa, joten vastauksessa on 2.
7. **Järkevyys.** Intensiteetti puolittuu vaiheittain: $\tfrac1{2}, \tfrac1{4}, \tfrac1{8}$. Kerros on paksumpi kuin yksi puoliintumispaksuus ${{dp}}\,\text{cm}$.

### `kuudestoistaosa`

**Tilanteet**

- *lyijy*: Lyijyssä gammasäteilyn puoliintumispaksuus on ${{dp}}\,\text{cm}$. Säteilyä vaimentaa lyijylevy.
- *betoni*: Betonissa gammasäteilyn puoliintumispaksuus on ${{dp}}\,\text{cm}$. Säteilyä vaimentaa betoniseinä.
- *vesi*: Vedessä gammasäteilyn puoliintumispaksuus on ${{dp}}\,\text{cm}$. Säteilyä vaimentaa vesikerros.

**Kysymys:** Kuinka paksu kerroksen on oltava, jotta säteilyn intensiteetti pienenee kuudestoistaosaan? Anna vastaus yksikössä $\text{cm}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $d_{1/2}={{dp}}\,\text{cm}$. Kysytty: kerroksen paksuus $d$.
2. **Periaate.** Puoliintumispaksuuden vahvuinen kerros puolittaa gammasäteilyn intensiteetin. Siksi $n$ tällaisen kerroksen jälkeen jäljellä on $\left(\tfrac12\right)^n$.
3. **Kaava.** $\left(\tfrac12\right)^n=\tfrac1{16}$, joten $n=4$. Paksuus on $d=nd_{1/2}$.
4. **Muunnokset.** Ei tarvita: paksuudet ovat senttimetreinä.
5. **Sijoitus.** $d=4\cdot{{dp}}\,\text{cm}$
6. **Vastaus.** $d={{a}}\,\text{cm}$. Puoliintumispaksuudessa on 2 merkitsevää numeroa, joten vastauksessa on 2.
7. **Järkevyys.** Intensiteetti puolittuu vaiheittain: $\tfrac1{2}, \tfrac1{4}, \tfrac1{8}, \tfrac1{16}$. Kerros on paksumpi kuin yksi puoliintumispaksuus ${{dp}}\,\text{cm}$.

### `puoliintumispaksuus`

**Tilanteet**

- *lyijy*: Gammasäteilyn intensiteetti pienenee kahdeksasosaan, kun säteilyä vaimentaa lyijylevy, jonka paksuus on ${{d}}\,\text{cm}$.
- *betoni*: Gammasäteilyn intensiteetti pienenee kahdeksasosaan, kun säteilyä vaimentaa betoniseinä, jonka paksuus on ${{d}}\,\text{cm}$.
- *vesi*: Gammasäteilyn intensiteetti pienenee kahdeksasosaan, kun säteilyä vaimentaa vesikerros, jonka paksuus on ${{d}}\,\text{cm}$.

**Kysymys:** Kuinka suuri gammasäteilyn puoliintumispaksuus on tässä aineessa? Anna vastaus yksikössä $\text{cm}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $d={{d}}\,\text{cm}$. Kysytty: puoliintumispaksuus $d_{1/2}$.
2. **Periaate.** Puoliintumispaksuuden vahvuinen kerros puolittaa gammasäteilyn intensiteetin. Siksi $n$ tällaisen kerroksen jälkeen jäljellä on $\left(\tfrac12\right)^n$.
3. **Kaava.** $\left(\tfrac12\right)^n=\tfrac18$, joten $n=3$. Yhtälöstä $d=nd_{1/2}$ saadaan $d_{1/2}=\dfrac{d}{n}$.
4. **Muunnokset.** Ei tarvita: paksuudet ovat senttimetreinä.
5. **Sijoitus.** $d_{1/2}=\dfrac{ {{d}}\,\text{cm} }{3}$
6. **Vastaus.** $d_{1/2}={{a}}\,\text{cm}$. Annetussa paksuudessa on 3 merkitsevää numeroa, joten vastauksessa on 3.
7. **Järkevyys.** Kolme puoliintumispaksuutta on yhteensä $3\cdot{{a}}\,\text{cm}\approx{{d}}\,\text{cm}$.

**Virhepalautteet**

- `neljasosa-nimittaja`: Kerroit puoliintumispaksuuden murtoluvun nimittäjällä. Kerrosten määrä on eksponentti $n$ yhtälössä $\left(\tfrac12\right)^n=\tfrac1{4}$.
- `neljasosa-jaettu`: Jaoit puoliintumispaksuuden. Jokainen puolitus tarvitsee yhden puoliintumispaksuuden lisää: $d=nd_{1/2}$.
- `neljasosa-yksi-liikaa`: Laskit yhden kerroksen liikaa. Säteily ennen ainetta ei ole puolitus: laske vain puolitukset, $1\to\tfrac12\to\tfrac14\to\dots$
- `kahdeksasosa-nimittaja`: Kerroit puoliintumispaksuuden murtoluvun nimittäjällä. Kerrosten määrä on eksponentti $n$ yhtälössä $\left(\tfrac12\right)^n=\tfrac1{8}$.
- `kahdeksasosa-jaettu`: Jaoit puoliintumispaksuuden. Jokainen puolitus tarvitsee yhden puoliintumispaksuuden lisää: $d=nd_{1/2}$.
- `kahdeksasosa-yksi-liikaa`: Laskit yhden kerroksen liikaa. Säteily ennen ainetta ei ole puolitus: laske vain puolitukset, $1\to\tfrac12\to\tfrac14\to\dots$
- `kuudestoistaosa-nimittaja`: Kerroit puoliintumispaksuuden murtoluvun nimittäjällä. Kerrosten määrä on eksponentti $n$ yhtälössä $\left(\tfrac12\right)^n=\tfrac1{16}$.
- `kuudestoistaosa-jaettu`: Jaoit puoliintumispaksuuden. Jokainen puolitus tarvitsee yhden puoliintumispaksuuden lisää: $d=nd_{1/2}$.
- `kuudestoistaosa-yksi-liikaa`: Laskit yhden kerroksen liikaa. Säteily ennen ainetta ei ole puolitus: laske vain puolitukset, $1\to\tfrac12\to\tfrac14\to\dots$
- `d-kerrottu`: Kerroit paksuuden. Annetussa kerroksessa on monta puoliintumispaksuutta, joten yksi on ohuempi kuin koko kerros: $d_{1/2}=d/n$.
- `d-nimittaja`: Jaoit paksuuden murtoluvun nimittäjällä. Jakaja on puolitusten määrä $n$, joka saadaan yhtälöstä $\left(\tfrac12\right)^n=\tfrac18$.
- `d-yksi-liikaa`: Laskit yhden puolituksen liikaa. Säteily ennen ainetta ei ole puolitus: laske vain puolitukset, $1\to\tfrac12\to\dots$

## Etäisyyslaki (`fy9-r-etaisyyslaki`)

### `kauemmas`

**Tilanteet**

- *laboratorio*: Laboratoriossa on pieni pistemäinen gammasäteilyn lähde. Työntekijä seisoo ensin etäisyydellä ${{r1}}\,\text{m}$ lähteestä ja siirtyy sitten etäisyydelle ${{r2}}\,\text{m}$. Ilma ei vaimenna säteilyä. Periaatekuva ei ole mittakaavassa.
- *teollisuus*: Teollisuuslaitoksen mittalaitteessa on pistemäinen gammalähde. Työntekijä seisoo ensin etäisyydellä ${{r1}}\,\text{m}$ lähteestä ja siirtyy sitten etäisyydelle ${{r2}}\,\text{m}$. Ilma ei vaimenna säteilyä. Periaatekuva ei ole mittakaavassa.
- *sairaala*: Sairaalan huoneessa on pistemäinen gammasäteilyn lähde. Työntekijä seisoo ensin etäisyydellä ${{r1}}\,\text{m}$ lähteestä ja siirtyy sitten etäisyydelle ${{r2}}\,\text{m}$. Ilma ei vaimenna säteilyä. Periaatekuva ei ole mittakaavassa.

**Kysymys:** Kuinka monta prosenttia annosnopeus uudessa paikassa on alkuperäisen paikan annosnopeudesta?

**Kuvan vaihtoehtoteksti:** Periaatekuva: pistemäinen säteilylähde ja kaksi etäisyyttä siitä. Sama säteilykeila levittäytyy kauempana pidemmälle kaarelle kuin lähempänä.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $r_1={{r1}}\,\text{m}$, $r_2={{r2}}\,\text{m}$. Kysytty: suhde $\dfrac{\dot H_2}{\dot H_1}$ prosentteina.
2. **Periaate.** Pistelähteen säteily leviää joka suuntaan pallon pinnalle. Pallon ala kasvaa verrannollisena etäisyyden neliöön, joten annosnopeus on kääntäen verrannollinen etäisyyden neliöön.
3. **Kaava.** $\dot H r^2$ on vakio, joten $\dfrac{\dot H_2}{\dot H_1}=\left(\dfrac{r_1}{r_2}\right)^2$
4. **Muunnokset.** Ei tarvita: etäisyydet ovat molemmat metreinä. Suhde kerrotaan lopuksi prosenteiksi: $1=100\,\%$.
5. **Sijoitus.** $\dfrac{\dot H_2}{\dot H_1}=\left(\dfrac{ {{r1}}\,\text{m} }{ {{r2}}\,\text{m} }\right)^2$
6. **Vastaus.** $\dfrac{\dot H_2}{\dot H_1}={{a}}\,\%$. Etäisyyksissä on 3 merkitsevää numeroa, joten vastauksessa on 3.
7. **Järkevyys.** Etäisyys kasvaa, joten annosnopeus pienenee ja suhde on alle $100\,\%$.

### `lahemmas`

**Tilanteet**

- *laboratorio*: Laboratoriossa on pieni pistemäinen gammasäteilyn lähde. Työntekijä seisoo ensin etäisyydellä ${{r1}}\,\text{m}$ lähteestä ja siirtyy sitten etäisyydelle ${{r2}}\,\text{m}$. Ilma ei vaimenna säteilyä. Periaatekuva ei ole mittakaavassa.
- *teollisuus*: Teollisuuslaitoksen mittalaitteessa on pistemäinen gammalähde. Työntekijä seisoo ensin etäisyydellä ${{r1}}\,\text{m}$ lähteestä ja siirtyy sitten etäisyydelle ${{r2}}\,\text{m}$. Ilma ei vaimenna säteilyä. Periaatekuva ei ole mittakaavassa.
- *sairaala*: Sairaalan huoneessa on pistemäinen gammasäteilyn lähde. Työntekijä seisoo ensin etäisyydellä ${{r1}}\,\text{m}$ lähteestä ja siirtyy sitten etäisyydelle ${{r2}}\,\text{m}$. Ilma ei vaimenna säteilyä. Periaatekuva ei ole mittakaavassa.

**Kysymys:** Kuinka monta prosenttia annosnopeus uudessa paikassa on alkuperäisen paikan annosnopeudesta?

**Kuvan vaihtoehtoteksti:** Periaatekuva: pistemäinen säteilylähde ja kaksi etäisyyttä siitä. Sama säteilykeila levittäytyy kauempana pidemmälle kaarelle kuin lähempänä.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $r_1={{r1}}\,\text{m}$, $r_2={{r2}}\,\text{m}$. Kysytty: suhde $\dfrac{\dot H_2}{\dot H_1}$ prosentteina.
2. **Periaate.** Pistelähteen säteily leviää joka suuntaan pallon pinnalle. Pallon ala kasvaa verrannollisena etäisyyden neliöön, joten annosnopeus on kääntäen verrannollinen etäisyyden neliöön.
3. **Kaava.** $\dot H r^2$ on vakio, joten $\dfrac{\dot H_2}{\dot H_1}=\left(\dfrac{r_1}{r_2}\right)^2$
4. **Muunnokset.** Ei tarvita: etäisyydet ovat molemmat metreinä. Suhde kerrotaan lopuksi prosenteiksi: $1=100\,\%$.
5. **Sijoitus.** $\dfrac{\dot H_2}{\dot H_1}=\left(\dfrac{ {{r1}}\,\text{m} }{ {{r2}}\,\text{m} }\right)^2$
6. **Vastaus.** $\dfrac{\dot H_2}{\dot H_1}={{a}}\,\%$. Etäisyyksissä on 3 merkitsevää numeroa, joten vastauksessa on 3.
7. **Järkevyys.** Etäisyys pienenee, joten annosnopeus kasvaa ja suhde on yli $100\,\%$.

**Virhepalautteet**

- `kauemmas-ei-nelio`: Etäisyyksien suhdetta ei ole korotettu toiseen. Pallon pinta-ala kasvaa etäisyyden neliössä, joten annosnopeus muuttuu suhteen neliön mukaan.
- `kauemmas-vaarin-pain`: Etäisyydet ovat väärin päin. Annosnopeus on kääntäen verrannollinen etäisyyden neliöön, joten vanha etäisyys on osoittajassa ja uusi nimittäjässä.
- `kauemmas-ei-prosentteja`: Vastaus on vielä desimaalilukuna. Muunna suhde prosenteiksi kertomalla se luvulla $100$.
- `lahemmas-ei-nelio`: Etäisyyksien suhdetta ei ole korotettu toiseen. Pallon pinta-ala kasvaa etäisyyden neliössä, joten annosnopeus muuttuu suhteen neliön mukaan.
- `lahemmas-vaarin-pain`: Etäisyydet ovat väärin päin. Annosnopeus on kääntäen verrannollinen etäisyyden neliöön, joten vanha etäisyys on osoittajassa ja uusi nimittäjässä.
- `lahemmas-ei-prosentteja`: Vastaus on vielä desimaalilukuna. Muunna suhde prosenteiksi kertomalla se luvulla $100$.
