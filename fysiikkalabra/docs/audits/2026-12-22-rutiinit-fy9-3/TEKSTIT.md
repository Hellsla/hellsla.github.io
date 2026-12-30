# FY9:n rutiiniharjoitusten kolmas erä (työjono 101.2): suomenkieliset tekstit hyväksyttäviksi

Yhdeksän pohjaa, 27 varianttia; 7 varianttia on kuvallisia (26 %). Paikkamerkit `{{…}}` ovat arvottavia lukuja (`{{a}}` on vastaus, `{{sn}}` merkitsevien numeroiden määrä).
Kuvat ovat olemassa olevia FY9-kuvia, joissa ei ole lukuarvoja. Englannin- ja selkokieliset tekstit ovat tiedostoissa `content/en/FY9/rutiinit/` ja `content/fi-easy/FY9/rutiinit/`.
Kaappauksissa on jokaisen pohjan kolme varianttia vierekkäin, ratkaisu auki.

## Käytetyt kuvat

Raitiovaunu (keskinopeus 2, keskikiihtyvyys 2, loppunopeus 1 varianttia):

![](../../../assets/pics/fy9/fy9-liike-hero.webp)

Tavaravaunut (kimmoton törmäys, 2 varianttia):

![](../../../assets/pics/fy9/fy9-sailymislait-hero.webp)

## Keskinopeus (`fy9-r-keskinopeus`)

### `kv-ms`

**Tilanteet**

- *keskusta*: Raitiovaunu kulkee keskustassa pysäkiltä seuraavalle. Pysäkkien väli on ${{dx}}\,\text{m}$ ja matka kestää ${{dt}}\,\text{s}$.
- *kampus*: Raitiovaunu kulkee yliopiston kampuksen ohi pysäkiltä seuraavalle. Pysäkkien väli on ${{dx}}\,\text{m}$ ja matka kestää ${{dt}}\,\text{s}$.
- *esikaupunki*: Raitiovaunu kulkee esikaupungissa pysäkiltä seuraavalle. Pysäkkien väli on ${{dx}}\,\text{m}$ ja matka kestää ${{dt}}\,\text{s}$.

**Kysymys:** Laske raitiovaunun keskinopeus yksikössä $\text{m/s}$.

**Kuvan vaihtoehtoteksti:** Raitiovaunu kulkee kaupungin kadulla kahden pysäkin välillä.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $\Delta x={{dx}}\,\text{m}$, $\Delta t={{dt}}\,\text{s}$. Kysytty: keskinopeus $v_\text{k}$ yksikössä $\text{m/s}$.
2. **Periaate.** Keskinopeus on siirtymä jaettuna siihen kuluneella ajalla. Raitiovaunu kulkee koko ajan samaan suuntaan.
3. **Kaava.** $v_\text{k}=\dfrac{\Delta x}{\Delta t}$
4. **Muunnokset.** Ei tarvita: matka on metreinä ja aika sekunteina.
5. **Sijoitus.** $v_\text{k}=\dfrac{{{dx}}\,\text{m}}{{{dt}}\,\text{s}}$
6. **Vastaus.** $v_\text{k}={{a}}\,\text{m/s}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: ${{a}}\,\text{m/s}\cdot{{dt}}\,\text{s}\approx{{dx}}\,\text{m}$. Kaupunkiliikenteessä raitiovaunun keskinopeus jää alle $10\,\text{m/s}$:n.

### `kv-kmh`

**Tilanteet**

- *keskusta*: Raitiovaunu kulkee keskustassa pysäkiltä seuraavalle. Pysäkkien väli on ${{dx}}\,\text{m}$ ja matka kestää ${{dt}}\,\text{s}$.
- *kampus*: Raitiovaunu kulkee yliopiston kampuksen ohi pysäkiltä seuraavalle. Pysäkkien väli on ${{dx}}\,\text{m}$ ja matka kestää ${{dt}}\,\text{s}$.
- *esikaupunki*: Raitiovaunu kulkee esikaupungissa pysäkiltä seuraavalle. Pysäkkien väli on ${{dx}}\,\text{m}$ ja matka kestää ${{dt}}\,\text{s}$.

**Kysymys:** Laske raitiovaunun keskinopeus yksikössä $\text{km/h}$.

**Kuvan vaihtoehtoteksti:** Raitiovaunu kulkee kaupungin kadulla kahden pysäkin välillä.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $\Delta x={{dx}}\,\text{m}$, $\Delta t={{dt}}\,\text{s}$. Kysytty: keskinopeus $v_\text{k}$ yksikössä $\text{km/h}$.
2. **Periaate.** Keskinopeus on siirtymä jaettuna siihen kuluneella ajalla. Raitiovaunu kulkee koko ajan samaan suuntaan.
3. **Kaava.** $v_\text{k}=\dfrac{\Delta x}{\Delta t}$
4. **Muunnokset.** Osamäärä on yksikössä $\text{m/s}$, ja $1\,\text{m/s}=3{,}6\,\text{km/h}$.
5. **Sijoitus.** $v_\text{k}=\dfrac{{{dx}}\,\text{m}}{{{dt}}\,\text{s}}\cdot\dfrac{3{,}6\,\text{km/h}}{1\,\text{m/s}}$
6. **Vastaus.** $v_\text{k}={{a}}\,\text{km/h}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: $\dfrac{ {{a}}\,\text{km/h} }{3{,}6}\cdot{{dt}}\,\text{s}\approx{{dx}}\,\text{m}$. Kaupungissa raitiovaunun keskinopeus jää yleensä alle $35\,\text{km/h}$:n.

### `kv-km-min`

**Tilanteet**

- *juoksija*: Juoksija juoksee suoraa tietä ${{dx}}\,\text{km}$ ajassa ${{dt}}\,\text{min}$.
- *pyoraily*: Pyöräilijä polkee suoraa pyörätietä ${{dx}}\,\text{km}$ ajassa ${{dt}}\,\text{min}$.
- *bussi*: Bussi ajaa suoraa maantietä ${{dx}}\,\text{km}$ ajassa ${{dt}}\,\text{min}$.

**Kysymys:** Laske keskinopeus yksikössä $\text{km/h}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $\Delta x={{dx}}\,\text{km}$, $\Delta t={{dt}}\,\text{min}$. Kysytty: keskinopeus $v_\text{k}$ yksikössä $\text{km/h}$.
2. **Periaate.** Keskinopeus on siirtymä jaettuna siihen kuluneella ajalla. Liike tapahtuu koko ajan samaan suuntaan.
3. **Kaava.** $v_\text{k}=\dfrac{\Delta x}{\Delta t}$
4. **Muunnokset.** Aika on minuutteina ja vastaus halutaan yksikössä $\text{km/h}$: $1\,\text{h}=60\,\text{min}$.
5. **Sijoitus.** $v_\text{k}=\dfrac{{{dx}}\,\text{km}}{{{dt}}\,\text{min}}\cdot\dfrac{60\,\text{min}}{1\,\text{h}}$
6. **Vastaus.** $v_\text{k}={{a}}\,\text{km/h}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: aika tunneina on $\dfrac{ {{dt}} }{60}\,\text{h}$, ja $v_\text{k}\,\Delta t\approx{{dx}}\,\text{km}$.

### Virhepalautteet

- `kv-ms-kaanteinen`: Jako on väärin päin. Keskinopeus on siirtymä jaettuna ajalla, ei aika jaettuna siirtymällä.
- `kv-ms-kertolasku`: Siirtymää ja aikaa ei kerrota keskenään. Keskinopeus on siirtymä jaettuna ajalla.
- `kv-kmh-ei-kmh`: Tulos on vielä yksikössä $\text{m/s}$. Kysytty yksikkö on $\text{km/h}$: $1\,\text{m/s}=3{,}6\,\text{km/h}$.
- `kv-kmh-jako36`: Muunnoskerroin on väärin päin. Kun yksiköstä $\text{m/s}$ siirrytään yksikköön $\text{km/h}$, lukuarvo kerrotaan luvulla $3{,}6$.
- `kv-km-min-ei-h`: Aika on vielä minuutteina. Kun vastaus on yksikössä $\text{km/h}$, aika pitää ilmaista tunteina: $1\,\text{h}=60\,\text{min}$.
- `kv-km-min-kerto-h`: Siirtymää ja aikaa ei kerrota keskenään. Keskinopeus on siirtymä jaettuna ajalla.

### Kaappaukset

390 px:

![Keskinopeus 390 px](kaappaukset/keskinopeus-390.png)

1280 px:

![Keskinopeus 1280 px](kaappaukset/keskinopeus-1280.png)

## Keskikiihtyvyys (`fy9-r-keskikiihtyvyys`)

### `kk-levosta`

**Tilanteet**

- *keskusta*: Raitiovaunu lähtee levosta keskustan pysäkiltä. Sen nopeus on ${{v}}\,\text{m/s}$ ajan ${{dt}}\,\text{s}$ kuluttua.
- *kampus*: Raitiovaunu lähtee levosta yliopiston pysäkiltä. Sen nopeus on ${{v}}\,\text{m/s}$ ajan ${{dt}}\,\text{s}$ kuluttua.
- *asema*: Raitiovaunu lähtee levosta rautatieaseman pysäkiltä. Sen nopeus on ${{v}}\,\text{m/s}$ ajan ${{dt}}\,\text{s}$ kuluttua.

**Kysymys:** Laske raitiovaunun keskikiihtyvyys.

**Kuvan vaihtoehtoteksti:** Raitiovaunu kulkee kaupungin kadulla kahden pysäkin välillä.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $v={{v}}\,\text{m/s}$, $\Delta t={{dt}}\,\text{s}$. Kysytty: keskikiihtyvyys $a_\text{k}$.
2. **Periaate.** Keskikiihtyvyys on nopeuden muutos jaettuna siihen kuluneella ajalla.
3. **Kaava.** $a_\text{k}=\dfrac{\Delta v}{\Delta t}=\dfrac{v}{\Delta t}$, koska $v_0=0$
4. **Muunnokset.** Ei tarvita: nopeus on yksikössä $\text{m/s}$ ja aika sekunteina.
5. **Sijoitus.** $a_\text{k}=\dfrac{{{v}}\,\text{m/s}}{{{dt}}\,\text{s}}$
6. **Vastaus.** $a_\text{k}={{a}}\,\text{m/s}^{2}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: ${{a}}\,\text{m/s}^{2}\cdot{{dt}}\,\text{s}\approx{{v}}\,\text{m/s}$. Raitiovaunun kiihtyvyys on suuruusluokkaa $1\,\text{m/s}^{2}$.

### `kk-kmh`

**Tilanteet**

- *keskusta*: Raitiovaunu lähtee levosta keskustan pysäkiltä. Sen nopeus on ${{v}}\,\text{km/h}$ ajan ${{dt}}\,\text{s}$ kuluttua.
- *kampus*: Raitiovaunu lähtee levosta yliopiston pysäkiltä. Sen nopeus on ${{v}}\,\text{km/h}$ ajan ${{dt}}\,\text{s}$ kuluttua.
- *asema*: Raitiovaunu lähtee levosta rautatieaseman pysäkiltä. Sen nopeus on ${{v}}\,\text{km/h}$ ajan ${{dt}}\,\text{s}$ kuluttua.

**Kysymys:** Laske raitiovaunun keskikiihtyvyys yksikössä $\text{m/s}^{2}$.

**Kuvan vaihtoehtoteksti:** Raitiovaunu kulkee kaupungin kadulla kahden pysäkin välillä.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $v={{v}}\,\text{km/h}$, $\Delta t={{dt}}\,\text{s}$. Kysytty: keskikiihtyvyys $a_\text{k}$.
2. **Periaate.** Keskikiihtyvyys on nopeuden muutos jaettuna siihen kuluneella ajalla.
3. **Kaava.** $a_\text{k}=\dfrac{\Delta v}{\Delta t}=\dfrac{v}{\Delta t}$, koska $v_0=0$
4. **Muunnokset.** Nopeus muunnetaan yksikköön $\text{m/s}$: $v=\dfrac{ {{v}} }{3{,}6}\,\text{m/s}$.
5. **Sijoitus.** $a_\text{k}=\dfrac{ \frac{ {{v}} }{3{,}6}\,\text{m/s} }{{{dt}}\,\text{s}}$
6. **Vastaus.** $a_\text{k}={{a}}\,\text{m/s}^{2}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: $a_\text{k}\,\Delta t\cdot3{,}6\approx{{v}}\,\text{km/h}$. Raitiovaunun kiihtyvyys on tavallisesti noin $1\,\text{m/s}^{2}$.

### `kk-muutos`

**Tilanteet**

- *auto*: Henkilöauton nopeus kasvaa suoralla tiellä arvosta ${{v0}}\,\text{m/s}$ arvoon ${{v}}\,\text{m/s}$ ajassa ${{dt}}\,\text{s}$.
- *moottoripyora*: Moottoripyörän nopeus kasvaa suoralla tiellä arvosta ${{v0}}\,\text{m/s}$ arvoon ${{v}}\,\text{m/s}$ ajassa ${{dt}}\,\text{s}$.
- *juna*: Junan nopeus kasvaa suoralla radalla arvosta ${{v0}}\,\text{m/s}$ arvoon ${{v}}\,\text{m/s}$ ajassa ${{dt}}\,\text{s}$.

**Kysymys:** Laske keskikiihtyvyys.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $v_0={{v0}}\,\text{m/s}$, $v={{v}}\,\text{m/s}$, $\Delta t={{dt}}\,\text{s}$. Kysytty: keskikiihtyvyys $a_\text{k}$.
2. **Periaate.** Keskikiihtyvyys on nopeuden muutos jaettuna siihen kuluneella ajalla.
3. **Kaava.** $a_\text{k}=\dfrac{\Delta v}{\Delta t}=\dfrac{v-v_0}{\Delta t}$
4. **Muunnokset.** Ei tarvita: nopeudet ovat yksikössä $\text{m/s}$ ja aika sekunteina.
5. **Sijoitus.** $a_\text{k}=\dfrac{{{v}}\,\text{m/s}-{{v0}}\,\text{m/s}}{{{dt}}\,\text{s}}$
6. **Vastaus.** $a_\text{k}={{a}}\,\text{m/s}^{2}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: ${{v0}}\,\text{m/s}+{{a}}\,\text{m/s}^{2}\cdot{{dt}}\,\text{s}\approx{{v}}\,\text{m/s}$. Kiihtyvyys on positiivinen, koska nopeus kasvaa.

### Virhepalautteet

- `kk-levosta-kaanteinen`: Jako on väärin päin. Kiihtyvyys on nopeuden muutos jaettuna ajalla.
- `kk-levosta-kerto`: Nopeutta ja aikaa ei kerrota keskenään. Kiihtyvyys on nopeuden muutos jaettuna ajalla.
- `kk-kmh-ei-ms`: Nopeus on vielä yksikössä $\text{km/h}$. Muunna se yksikköön $\text{m/s}$ jakamalla luvulla $3{,}6$.
- `kk-kmh-kaanteinen`: Jako on väärin päin. Kiihtyvyys on nopeuden muutos jaettuna ajalla.
- `kk-muutos-unohdus-v0`: Alkunopeus puuttuu. Kiihtyvyyteen tarvitaan nopeuden muutos $v-v_0$, ei loppunopeutta.
- `kk-muutos-summa`: Nopeudet on laskettu yhteen. Nopeuden muutos on erotus: loppunopeus miinus alkunopeus.

### Kaappaukset

390 px:

![Keskikiihtyvyys 390 px](kaappaukset/keskikiihtyvyys-390.png)

1280 px:

![Keskikiihtyvyys 1280 px](kaappaukset/keskikiihtyvyys-1280.png)

## Loppunopeus tasaisesti kiihtyvässä liikkeessä (`fy9-r-loppunopeus`)

### `ln-ms`

**Tilanteet**

- *auto*: Auton nopeus on ${{v0}}\,\text{m/s}$. Se kiihtyy suoralla tiellä kiihtyvyydellä ${{kiih}}\,\text{m/s}^{2}$ ajan ${{t}}\,\text{s}$.
- *juna*: Junan nopeus on ${{v0}}\,\text{m/s}$. Se kiihtyy suoralla radalla kiihtyvyydellä ${{kiih}}\,\text{m/s}^{2}$ ajan ${{t}}\,\text{s}$.
- *moottoripyora*: Moottoripyörän nopeus on ${{v0}}\,\text{m/s}$. Se kiihtyy suoralla tiellä kiihtyvyydellä ${{kiih}}\,\text{m/s}^{2}$ ajan ${{t}}\,\text{s}$.

**Kysymys:** Laske nopeus kiihdytyksen lopussa.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $v_0={{v0}}\,\text{m/s}$, $a={{kiih}}\,\text{m/s}^{2}$, $t={{t}}\,\text{s}$. Kysytty: loppunopeus $v$.
2. **Periaate.** Kiihtyvyys on vakio, joten nopeus muuttuu joka sekunti yhtä paljon.
3. **Kaava.** $v=v_0+a\,t$
4. **Muunnokset.** Ei tarvita: yksiköt ovat $\text{m/s}$, $\text{m/s}^{2}$ ja $\text{s}$.
5. **Sijoitus.** $v={{v0}}\,\text{m/s}+{{kiih}}\,\text{m/s}^{2}\cdot{{t}}\,\text{s}$
6. **Vastaus.** $v={{a}}\,\text{m/s}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: ${{a}}\,\text{m/s}-{{v0}}\,\text{m/s}\approx a\,t$. Nopeus on suurempi kuin alussa, koska kappale kiihtyy.

### `ln-levosta`

**Tilanteet**

- *keskusta*: Raitiovaunu lähtee levosta keskustan pysäkiltä ja kiihtyy kiihtyvyydellä ${{kiih}}\,\text{m/s}^{2}$ ajan ${{t}}\,\text{s}$.
- *kampus*: Raitiovaunu lähtee levosta yliopiston pysäkiltä ja kiihtyy kiihtyvyydellä ${{kiih}}\,\text{m/s}^{2}$ ajan ${{t}}\,\text{s}$.
- *asema*: Raitiovaunu lähtee levosta rautatieaseman pysäkiltä ja kiihtyy kiihtyvyydellä ${{kiih}}\,\text{m/s}^{2}$ ajan ${{t}}\,\text{s}$.

**Kysymys:** Laske raitiovaunun nopeus kiihdytyksen lopussa.

**Kuvan vaihtoehtoteksti:** Raitiovaunu kulkee kaupungin kadulla kahden pysäkin välillä.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $a={{kiih}}\,\text{m/s}^{2}$, $t={{t}}\,\text{s}$. Kysytty: loppunopeus $v$.
2. **Periaate.** Kiihtyvyys on vakio, joten nopeus muuttuu joka sekunti yhtä paljon.
3. **Kaava.** $v=v_0+a\,t=a\,t$, koska $v_0=0$
4. **Muunnokset.** Ei tarvita: yksiköt ovat $\text{m/s}$, $\text{m/s}^{2}$ ja $\text{s}$.
5. **Sijoitus.** $v={{kiih}}\,\text{m/s}^{2}\cdot{{t}}\,\text{s}$
6. **Vastaus.** $v={{a}}\,\text{m/s}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: $\dfrac{ {{a}}\,\text{m/s} }{{{kiih}}\,\text{m/s}^{2}}\approx{{t}}\,\text{s}$.

### `ln-jarrutus`

**Tilanteet**

- *auto*: Auton nopeus on ${{v0}}\,\text{m/s}$. Se jarruttaa suoralla tiellä hidastuvuudella ${{kiih}}\,\text{m/s}^{2}$ ajan ${{t}}\,\text{s}$.
- *moottoripyora*: Moottoripyörän nopeus on ${{v0}}\,\text{m/s}$. Se jarruttaa suoralla tiellä hidastuvuudella ${{kiih}}\,\text{m/s}^{2}$ ajan ${{t}}\,\text{s}$.
- *juna*: Junan nopeus on ${{v0}}\,\text{m/s}$. Se jarruttaa suoralla radalla hidastuvuudella ${{kiih}}\,\text{m/s}^{2}$ ajan ${{t}}\,\text{s}$.

**Kysymys:** Laske nopeus jarrutuksen lopussa.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $v_0={{v0}}\,\text{m/s}$, $a={{kiih}}\,\text{m/s}^{2}$, $t={{t}}\,\text{s}$. Kysytty: loppunopeus $v$.
2. **Periaate.** Kiihtyvyys on vakio, joten nopeus muuttuu joka sekunti yhtä paljon. Jarrutuksessa kiihtyvyys on liikettä vastaan, joten nopeus pienenee.
3. **Kaava.** $v=v_0-a\,t$
4. **Muunnokset.** Ei tarvita: yksiköt ovat $\text{m/s}$, $\text{m/s}^{2}$ ja $\text{s}$.
5. **Sijoitus.** $v={{v0}}\,\text{m/s}-{{kiih}}\,\text{m/s}^{2}\cdot{{t}}\,\text{s}$
6. **Vastaus.** $v={{a}}\,\text{m/s}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: ${{a}}\,\text{m/s}+{{kiih}}\,\text{m/s}^{2}\cdot{{t}}\,\text{s}\approx{{v0}}\,\text{m/s}$. Nopeus on pienempi kuin alussa.

### Virhepalautteet

- `ln-ms-ilman-v0`: Alkunopeus puuttuu. Kiihtyvyys kertoo vain nopeuden muutoksen, joten se pitää yhdistää alkunopeuteen.
- `ln-ms-ilman-t`: Aika puuttuu kiihtyvyyden kertoimena. Nopeuden muutos on kiihtyvyys kertaa aika.
- `ln-levosta-jako`: Kiihtyvyyttä ei jaeta ajalla. Nopeuden muutos on kiihtyvyys kertaa aika.
- `ln-levosta-puolet`: Kerroin $\tfrac12$ kuuluu kuljetun matkan kaavaan, ei nopeuden kaavaan.
- `ln-jarrutus-etumerkki`: Jarrutuksessa nopeus pienenee. Nopeuden muutos vähennetään alkunopeudesta, ei lisätä siihen.
- `ln-jarrutus-ilman-v0`: Alkunopeus puuttuu. Kiihtyvyys kertoo vain nopeuden muutoksen, joten se pitää yhdistää alkunopeuteen.

### Kaappaukset

390 px:

![Loppunopeus tasaisesti kiihtyvässä liikkeessä 390 px](kaappaukset/loppunopeus-390.png)

1280 px:

![Loppunopeus tasaisesti kiihtyvässä liikkeessä 1280 px](kaappaukset/loppunopeus-1280.png)

## Liikemäärä (`fy9-r-liikemaara`)

### `lm-kg`

**Tilanteet**

- *juoksija*: Juoksijan massa on ${{m}}\,\text{kg}$ ja nopeus ${{v}}\,\text{m/s}$.
- *luistelija*: Luistelijan massa on ${{m}}\,\text{kg}$ ja nopeus ${{v}}\,\text{m/s}$.
- *curling*: Jäällä liukuvan curlingkiven massa on ${{m}}\,\text{kg}$ ja nopeus ${{v}}\,\text{m/s}$.

**Kysymys:** Laske liikemäärän suuruus.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $m={{m}}\,\text{kg}$, $v={{v}}\,\text{m/s}$. Kysytty: liikemäärä $p$.
2. **Periaate.** Liikkuvalla kappaleella on liikemäärä, joka on massan ja nopeuden tulo.
3. **Kaava.** $p=mv$
4. **Muunnokset.** Ei tarvita: massa on kilogrammoina ja nopeus yksikössä $\text{m/s}$.
5. **Sijoitus.** $p={{m}}\,\text{kg}\cdot{{v}}\,\text{m/s}$
6. **Vastaus.** $p={{a}}\,\text{kg}\cdot\text{m/s}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: $\dfrac{ {{a}}\,\text{kg}\cdot\text{m/s} }{{{m}}\,\text{kg}}\approx{{v}}\,\text{m/s}$.

### `lm-g`

**Tilanteet**

- *tennis*: Lyödyn tennispallon massa on ${{m}}\,\text{g}$ ja nopeus ${{v}}\,\text{m/s}$.
- *salibandy*: Salibandypallon massa on ${{m}}\,\text{g}$ ja nopeus ${{v}}\,\text{m/s}$.
- *kiekko*: Jääkiekon massa on ${{m}}\,\text{g}$ ja nopeus ${{v}}\,\text{m/s}$.

**Kysymys:** Laske liikemäärän suuruus yksikössä $\text{kg}\cdot\text{m/s}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $m={{m}}\,\text{g}$, $v={{v}}\,\text{m/s}$. Kysytty: liikemäärä $p$.
2. **Periaate.** Liikkuvalla kappaleella on liikemäärä, joka on massan ja nopeuden tulo.
3. **Kaava.** $p=mv$
4. **Muunnokset.** Massa muunnetaan kilogrammoiksi: $m={{m}}\cdot0{,}001\,\text{kg}$.
5. **Sijoitus.** $p={{m}}\cdot0{,}001\,\text{kg}\cdot{{v}}\,\text{m/s}$
6. **Vastaus.** $p={{a}}\,\text{kg}\cdot\text{m/s}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: $\dfrac{ {{a}}\,\text{kg}\cdot\text{m/s} }{{{v}}\,\text{m/s}}\approx{{m}}\cdot0{,}001\,\text{kg}$. Pienen pallon tai kiekon liikemäärä on muutamia $\text{kg}\cdot\text{m/s}$ tai vähemmän.

### `lm-kmh`

**Tilanteet**

- *pyorailija*: Pyöräilijän ja pyörän yhteinen massa on ${{m}}\,\text{kg}$ ja nopeus ${{v}}\,\text{km/h}$.
- *kelkkailija*: Kelkkailijan ja kelkan yhteinen massa on ${{m}}\,\text{kg}$ ja nopeus ${{v}}\,\text{km/h}$.
- *lautailija*: Lumilautailijan massa on ${{m}}\,\text{kg}$ ja nopeus ${{v}}\,\text{km/h}$.

**Kysymys:** Laske liikemäärän suuruus.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $m={{m}}\,\text{kg}$, $v={{v}}\,\text{km/h}$. Kysytty: liikemäärä $p$.
2. **Periaate.** Liikkuvalla kappaleella on liikemäärä, joka on massan ja nopeuden tulo.
3. **Kaava.** $p=mv$
4. **Muunnokset.** Nopeus muunnetaan yksikköön $\text{m/s}$: $v=\dfrac{ {{v}} }{3{,}6}\,\text{m/s}$.
5. **Sijoitus.** $p={{m}}\,\text{kg}\cdot\dfrac{ {{v}} }{3{,}6}\,\text{m/s}$
6. **Vastaus.** $p={{a}}\,\text{kg}\cdot\text{m/s}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: $\dfrac{p}{m}\cdot3{,}6\approx{{v}}\,\text{km/h}$.

### Virhepalautteet

- `lm-kg-jako`: Massaa ei jaeta nopeudella. Liikemäärä on massan ja nopeuden tulo.
- `lm-kg-nelio`: Nopeus ei ole neliössä. Neliö kuuluu liike-energiaan, ei liikemäärään.
- `lm-g-ei-kg`: Massa on vielä grammoina. Muunna se kilogrammoiksi: $1\,\text{g}=0{,}001\,\text{kg}$.
- `lm-g-jako`: Massaa ei jaeta nopeudella. Liikemäärä on massan ja nopeuden tulo.
- `lm-kmh-ei-ms`: Nopeus on vielä yksikössä $\text{km/h}$. Muunna se yksikköön $\text{m/s}$ jakamalla luvulla $3{,}6$.
- `lm-kmh-kerroin`: Muunnoskerroin on väärin päin. Yksiköstä $\text{km/h}$ yksikköön $\text{m/s}$ jaetaan luvulla $3{,}6$.

### Kaappaukset

390 px:

![Liikemäärä 390 px](kaappaukset/liikemaara-390.png)

1280 px:

![Liikemäärä 1280 px](kaappaukset/liikemaara-1280.png)

## Täysin kimmoton törmäys (`fy9-r-kimmoton-tormays`)

### `tk-ms`

**Tilanteet**

- *ratapiha*: Ratapihalla tavaravaunu, jonka massa on ${{m1}}\,\text{t}$, liikkuu nopeudella ${{v1}}\,\text{m/s}$ kohti paikallaan olevaa vaunua, jonka massa on ${{m2}}\,\text{t}$. Vaunut kytkeytyvät yhteen.
- *satama*: Sataman raiteella tavaravaunu, jonka massa on ${{m1}}\,\text{t}$, liikkuu nopeudella ${{v1}}\,\text{m/s}$ kohti paikallaan olevaa vaunua, jonka massa on ${{m2}}\,\text{t}$. Vaunut kytkeytyvät yhteen.
- *tehdas*: Tehtaan pistoraiteella tavaravaunu, jonka massa on ${{m1}}\,\text{t}$, liikkuu nopeudella ${{v1}}\,\text{m/s}$ kohti paikallaan olevaa vaunua, jonka massa on ${{m2}}\,\text{t}$. Vaunut kytkeytyvät yhteen.

**Kysymys:** Laske vaunujen yhteinen nopeus törmäyksen jälkeen.

**Kuvan vaihtoehtoteksti:** Kaksi tavaravaunua samalla suoralla raiteella. Vasen vaunu liikkuu kohti oikeaa vaunua, joka seisoo paikallaan.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $m_1={{m1}}\,\text{t}$, $m_2={{m2}}\,\text{t}$, $v_1={{v1}}\,\text{m/s}$. Kysytty: yhteinen nopeus $u$.
2. **Periaate.** Ulkoisten voimien impulssi on törmäyksessä merkityksettömän pieni, joten liikemäärä säilyy. Kappaleet liikkuvat törmäyksen jälkeen yhdessä.
3. **Kaava.** $m_1v_1=(m_1+m_2)\,u$, josta $u=\dfrac{m_1v_1}{m_1+m_2}$
4. **Muunnokset.** Ei tarvita: massojen suhteessa yksikkö $\text{t}$ supistuu pois.
5. **Sijoitus.** $u=\dfrac{{{m1}}\,\text{t}\cdot{{v1}}\,\text{m/s}}{{{m1}}\,\text{t}+{{m2}}\,\text{t}}$
6. **Vastaus.** $u={{a}}\,\text{m/s}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: yhteinen nopeus $u$ on pienempi kuin $v_1$, koska sama liikemäärä jakautuu suuremmalle massalle.

### `tk-kmh`

**Tilanteet**

- *ratapiha*: Ratapihalla tavaravaunu, jonka massa on ${{m1}}\,\text{t}$, liikkuu nopeudella ${{v1}}\,\text{km/h}$ kohti paikallaan olevaa vaunua, jonka massa on ${{m2}}\,\text{t}$. Vaunut kytkeytyvät yhteen.
- *satama*: Sataman raiteella tavaravaunu, jonka massa on ${{m1}}\,\text{t}$, liikkuu nopeudella ${{v1}}\,\text{km/h}$ kohti paikallaan olevaa vaunua, jonka massa on ${{m2}}\,\text{t}$. Vaunut kytkeytyvät yhteen.
- *tehdas*: Tehtaan pistoraiteella tavaravaunu, jonka massa on ${{m1}}\,\text{t}$, liikkuu nopeudella ${{v1}}\,\text{km/h}$ kohti paikallaan olevaa vaunua, jonka massa on ${{m2}}\,\text{t}$. Vaunut kytkeytyvät yhteen.

**Kysymys:** Laske vaunujen yhteinen nopeus törmäyksen jälkeen yksikössä $\text{m/s}$.

**Kuvan vaihtoehtoteksti:** Kaksi tavaravaunua samalla suoralla raiteella. Vasen vaunu liikkuu kohti oikeaa vaunua, joka seisoo paikallaan.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $m_1={{m1}}\,\text{t}$, $m_2={{m2}}\,\text{t}$, $v_1={{v1}}\,\text{km/h}$. Kysytty: yhteinen nopeus $u$.
2. **Periaate.** Ulkoisten voimien impulssi on törmäyksessä merkityksettömän pieni, joten liikemäärä säilyy. Kappaleet liikkuvat törmäyksen jälkeen yhdessä.
3. **Kaava.** $m_1v_1=(m_1+m_2)\,u$, josta $u=\dfrac{m_1v_1}{m_1+m_2}$
4. **Muunnokset.** Nopeus muunnetaan yksikköön $\text{m/s}$: $v_1=\dfrac{ {{v1}} }{3{,}6}\,\text{m/s}$.
5. **Sijoitus.** $u=\dfrac{{{m1}}\,\text{t}\cdot\frac{ {{v1}} }{3{,}6}\,\text{m/s} }{{{m1}}\,\text{t}+{{m2}}\,\text{t}}$
6. **Vastaus.** $u={{a}}\,\text{m/s}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: yhteinen nopeus $u$ on pienempi kuin $v_1$, koska sama liikemäärä jakautuu suuremmalle massalle.

### `tk-kg`

**Tilanteet**

- *luistelijat*: Luistelija, jonka massa on ${{m1}}\,\text{kg}$, liukuu nopeudella ${{v1}}\,\text{m/s}$ paikallaan seisovan luistelijan luo. Tämän massa on ${{m2}}\,\text{kg}$. He tarttuvat toisiinsa.
- *vaunut*: Oppitunnin kokeessa vaunu, jonka massa on ${{m1}}\,\text{kg}$, liikkuu radalla nopeudella ${{v1}}\,\text{m/s}$ kohti paikallaan olevaa vaunua, jonka massa on ${{m2}}\,\text{kg}$. Vaunut tarttuvat yhteen.
- *pulkat*: Pulkka kuormineen, massa ${{m1}}\,\text{kg}$, liukuu tasaisella jäällä nopeudella ${{v1}}\,\text{m/s}$ paikallaan olevaan pulkkaan, jonka massa kuormineen on ${{m2}}\,\text{kg}$. Pulkat jäävät kiinni toisiinsa.

**Kysymys:** Laske yhteinen nopeus törmäyksen jälkeen.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $m_1={{m1}}\,\text{kg}$, $m_2={{m2}}\,\text{kg}$, $v_1={{v1}}\,\text{m/s}$. Kysytty: yhteinen nopeus $u$.
2. **Periaate.** Ulkoisten voimien impulssi on törmäyksessä merkityksettömän pieni, joten liikemäärä säilyy. Kappaleet liikkuvat törmäyksen jälkeen yhdessä.
3. **Kaava.** $m_1v_1=(m_1+m_2)\,u$, josta $u=\dfrac{m_1v_1}{m_1+m_2}$
4. **Muunnokset.** Ei tarvita: massat ovat kilogrammoina ja nopeus yksikössä $\text{m/s}$.
5. **Sijoitus.** $u=\dfrac{{{m1}}\,\text{kg}\cdot{{v1}}\,\text{m/s}}{{{m1}}\,\text{kg}+{{m2}}\,\text{kg}}$
6. **Vastaus.** $u={{a}}\,\text{m/s}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: yhteinen nopeus $u$ on pienempi kuin $v_1$, koska sama liikemäärä jakautuu suuremmalle massalle.

### Virhepalautteet

- `tk-ms-vain-m2`: Nimittäjästä puuttuu liikkuvan kappaleen massa. Törmäyksen jälkeen molemmat massat liikkuvat yhdessä.
- `tk-ms-vaara-massa`: Osoittajassa on väärä massa. Alkutilassa vain liikkuvalla kappaleella on liikemäärää.
- `tk-kmh-ei-ms`: Nopeus on vielä yksikössä $\text{km/h}$. Muunna se yksikköön $\text{m/s}$ jakamalla luvulla $3{,}6$.
- `tk-kmh-vain-m2`: Nimittäjästä puuttuu liikkuvan kappaleen massa. Törmäyksen jälkeen molemmat massat liikkuvat yhdessä.
- `tk-kg-vain-m2`: Nimittäjästä puuttuu liikkuvan kappaleen massa. Törmäyksen jälkeen molemmat massat liikkuvat yhdessä.
- `tk-kg-vaara-massa`: Osoittajassa on väärä massa. Alkutilassa vain liikkuvalla kappaleella on liikemäärää.

### Kaappaukset

390 px:

![Täysin kimmoton törmäys 390 px](kaappaukset/kimmoton-tormays-390.png)

1280 px:

![Täysin kimmoton törmäys 1280 px](kaappaukset/kimmoton-tormays-1280.png)

## Nousukorkeus energiaperiaatteella (`fy9-r-nousukorkeus`)

### `nk-ms`

**Tilanteet**

- *pallo*: Pallo heitetään suoraan ylös. Lähtönopeus on ${{v}}\,\text{m/s}$. Putoamiskiihtyvyys on $g={{g}}\,\text{m/s}^{2}$.
- *suihkulahde*: Suihkulähteen vesi suihkuaa suoraan ylös. Lähtönopeus on ${{v}}\,\text{m/s}$. Putoamiskiihtyvyys on $g={{g}}\,\text{m/s}^{2}$.
- *trampoliini*: Hyppääjä ponnahtaa trampoliinista suoraan ylös. Lähtönopeus on ${{v}}\,\text{m/s}$. Putoamiskiihtyvyys on $g={{g}}\,\text{m/s}^{2}$.

**Kysymys:** Ilmanvastusta ja kitkaa ei oteta huomioon. Kuinka suuri on nousukorkeus lähtökohdasta? Anna vastaus metreinä.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $v={{v}}\,\text{m/s}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: nousukorkeus $h$.
2. **Periaate.** Ilmanvastusta ja kitkaa ei oteta huomioon, joten mekaaninen energia säilyy. Ylimmässä kohdassa liike-energia on muuttunut potentiaalienergiaksi.
3. **Kaava.** $\tfrac12 mv^2=mgh$, josta $h=\dfrac{v^2}{2g}$
4. **Muunnokset.** Ei tarvita: nopeus on yksikössä $\text{m/s}$.
5. **Sijoitus.** $h=\dfrac{({{v}}\,\text{m/s})^2}{2\cdot{{g}}\,\text{m/s}^{2}}$
6. **Vastaus.** $h={{a}}\,\text{m}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: käänteinen lasku $v=\sqrt{2gh}$ antaa takaisin lähtönopeuden ${{v}}\,\text{m/s}$. Massa supistuu pois, joten korkeus ei riipu massasta.

### `nk-kmh`

**Tilanteet**

- *pyora*: Pyöräilijä rullaa polkematta ylämäkeen. Lähtönopeus on ${{v}}\,\text{km/h}$. Putoamiskiihtyvyys on $g={{g}}\,\text{m/s}^{2}$.
- *pallo*: Pallo potkaistaan suoraan ylös. Lähtönopeus on ${{v}}\,\text{km/h}$. Putoamiskiihtyvyys on $g={{g}}\,\text{m/s}^{2}$.
- *skeitti*: Rullalautailija rullaa ylös ramppia. Lähtönopeus on ${{v}}\,\text{km/h}$. Putoamiskiihtyvyys on $g={{g}}\,\text{m/s}^{2}$.

**Kysymys:** Ilmanvastusta ja kitkaa ei oteta huomioon. Kuinka suuri on nousukorkeus lähtökohdasta? Anna vastaus metreinä.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $v={{v}}\,\text{km/h}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: nousukorkeus $h$.
2. **Periaate.** Ilmanvastusta ja kitkaa ei oteta huomioon, joten mekaaninen energia säilyy. Ylimmässä kohdassa liike-energia on muuttunut potentiaalienergiaksi.
3. **Kaava.** $\tfrac12 mv^2=mgh$, josta $h=\dfrac{v^2}{2g}$
4. **Muunnokset.** Nopeus muunnetaan yksikköön $\text{m/s}$: $v=\dfrac{ {{v}} }{3{,}6}\,\text{m/s}$.
5. **Sijoitus.** $h=\dfrac{(\frac{ {{v}} }{3{,}6}\,\text{m/s})^2}{2\cdot{{g}}\,\text{m/s}^{2}}$
6. **Vastaus.** $h={{a}}\,\text{m}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: käänteinen lasku $v=\sqrt{2gh}$ antaa takaisin lähtönopeuden ${{v}}\,\text{km/h}$. Massa supistuu pois, joten korkeus ei riipu massasta.

### `nk-cm`

**Tilanteet**

- *sammakko*: Sammakko hyppää suoraan ylös. Lähtönopeus on ${{v}}\,\text{m/s}$. Putoamiskiihtyvyys on $g={{g}}\,\text{m/s}^{2}$.
- *koripallo*: Koripalloilija ponnistaa suoraan ylös. Tarkastele painopisteen liikettä. Lähtönopeus on ${{v}}\,\text{m/s}$. Putoamiskiihtyvyys on $g={{g}}\,\text{m/s}^{2}$.
- *heinasirkka*: Heinäsirkka ponnahtaa suoraan ylös. Lähtönopeus on ${{v}}\,\text{m/s}$. Putoamiskiihtyvyys on $g={{g}}\,\text{m/s}^{2}$.

**Kysymys:** Ilmanvastusta ei oteta huomioon. Kuinka monta senttimetriä painopiste nousee lähtökohdasta?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $v={{v}}\,\text{m/s}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: nousukorkeus $h$.
2. **Periaate.** Ilmanvastusta ja kitkaa ei oteta huomioon, joten mekaaninen energia säilyy. Ylimmässä kohdassa liike-energia on muuttunut potentiaalienergiaksi.
3. **Kaava.** $\tfrac12 mv^2=mgh$, josta $h=\dfrac{v^2}{2g}$
4. **Muunnokset.** Tulos muunnetaan senttimetreiksi: $1\,\text{m}=100\,\text{cm}$.
5. **Sijoitus.** $h=\dfrac{({{v}}\,\text{m/s})^2}{2\cdot{{g}}\,\text{m/s}^{2}}\cdot\dfrac{100\,\text{cm}}{1\,\text{m}}$
6. **Vastaus.** $h={{a}}\,\text{cm}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: käänteinen lasku $v=\sqrt{2gh}$ antaa takaisin lähtönopeuden ${{v}}\,\text{m/s}$. Massa supistuu pois, joten korkeus ei riipu massasta.

### Virhepalautteet

- `nk-ms-ilman-puolikasta`: Kerroin $\tfrac12$ liike-energiasta puuttuu. Yhtälöstä $\tfrac12 mv^2=mgh$ saadaan $h=\dfrac{v^2}{2g}$.
- `nk-ms-ei-neliota`: Nopeus pitää korottaa toiseen, koska liike-energia on verrannollinen nopeuden neliöön.
- `nk-kmh-ei-ms`: Nopeus on vielä yksikössä $\text{km/h}$. Muunna se yksikköön $\text{m/s}$ jakamalla luvulla $3{,}6$.
- `nk-kmh-ilman-puolikasta`: Kerroin $\tfrac12$ liike-energiasta puuttuu. Yhtälöstä $\tfrac12 mv^2=mgh$ saadaan $h=\dfrac{v^2}{2g}$.
- `nk-cm-ei-cm`: Tulos on vielä metreinä. Kysytty yksikkö on senttimetri: $1\,\text{m}=100\,\text{cm}$.
- `nk-cm-ei-neliota`: Nopeus pitää korottaa toiseen, koska liike-energia on verrannollinen nopeuden neliöön.

### Kaappaukset

390 px:

![Nousukorkeus energiaperiaatteella 390 px](kaappaukset/nousukorkeus-390.png)

1280 px:

![Nousukorkeus energiaperiaatteella 1280 px](kaappaukset/nousukorkeus-1280.png)

## Voiman momentti (`fy9-r-momentti`)

### `mm-nm`

**Tilanteet**

- *jakoavain*: Mutteria kierretään jakoavaimella. Voima kohdistuu kohtisuorasti avaimen varteen. Voima on ${{F}}\,\text{N}$ ja voiman varsi ${{r}}\,\text{m}$.
- *ovi*: Ovea työnnetään kohtisuorasti oven pintaa vasten. Voima on ${{F}}\,\text{N}$ ja voiman varsi ${{r}}\,\text{m}$.
- *poljin*: Pyöräilijä painaa poljinta kohtisuorasti polkimen varteen. Voima on ${{F}}\,\text{N}$ ja voiman varsi ${{r}}\,\text{m}$.

**Kysymys:** Laske voiman momentti akselin suhteen.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $F={{F}}\,\text{N}$, $r={{r}}\,\text{m}$. Kysytty: voiman momentti $M$.
2. **Periaate.** Voiman momentti on voiman ja voiman varren tulo. Varsi on akselin kohtisuora etäisyys voiman vaikutussuorasta.
3. **Kaava.** $M=Fr$
4. **Muunnokset.** Ei tarvita: voima on newtoneina ja varsi metreinä.
5. **Sijoitus.** $M={{F}}\,\text{N}\cdot{{r}}\,\text{m}$
6. **Vastaus.** $M={{a}}\,\text{Nm}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: $\dfrac{ {{a}}\,\text{Nm} }{{{r}}\,\text{m}}\approx{{F}}\,\text{N}$.

### `mm-cm`

**Tilanteet**

- *jakoavain*: Pultti kiristetään jakoavaimella. Voima kohdistuu kohtisuorasti avaimen varteen. Voima on ${{F}}\,\text{N}$ ja voiman varsi ${{r}}\,\text{cm}$.
- *kahva*: Ovenkahvaa painetaan alaspäin kohtisuorasti kahvan vartta vasten. Voima on ${{F}}\,\text{N}$ ja voiman varsi ${{r}}\,\text{cm}$.
- *hana*: Vesihanan vipua vedetään kohtisuorasti vipuun nähden. Voima on ${{F}}\,\text{N}$ ja voiman varsi ${{r}}\,\text{cm}$.

**Kysymys:** Laske voiman momentti akselin suhteen yksikössä $\text{Nm}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $F={{F}}\,\text{N}$, $r={{r}}\,\text{cm}$. Kysytty: voiman momentti $M$.
2. **Periaate.** Voiman momentti on voiman ja voiman varren tulo. Varsi on akselin kohtisuora etäisyys voiman vaikutussuorasta.
3. **Kaava.** $M=Fr$
4. **Muunnokset.** Varsi muunnetaan metreiksi: $1\,\text{cm}=0{,}01\,\text{m}$.
5. **Sijoitus.** $M={{F}}\,\text{N}\cdot{{r}}\cdot0{,}01\,\text{m}$
6. **Vastaus.** $M={{a}}\,\text{Nm}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: $\dfrac{ {{a}}\,\text{Nm} }{{{F}}\,\text{N}}\approx{{r}}\cdot0{,}01\,\text{m}$.

### `mm-massa`

**Tilanteet**

- *lauta*: Lapsi, jonka massa on ${{m}}\,\text{kg}$, istuu keinulaudalla etäisyydellä ${{r}}\,\text{m}$ tukipisteestä. Putoamiskiihtyvyys on $g={{g}}\,\text{m/s}^{2}$.
- *amparimuuri*: Ämpäri, jonka massa sisältöineen on ${{m}}\,\text{kg}$, riippuu vaakasuorassa orressa etäisyydellä ${{r}}\,\text{m}$ orren kiinnityskohdasta. Putoamiskiihtyvyys on $g={{g}}\,\text{m/s}^{2}$.
- *kyltti*: Kyltti, jonka massa on ${{m}}\,\text{kg}$, riippuu vaakasuorasta tangosta etäisyydellä ${{r}}\,\text{m}$ seinästä. Putoamiskiihtyvyys on $g={{g}}\,\text{m/s}^{2}$.

**Kysymys:** Kuinka suuri on painon momentti tukipisteen suhteen?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $m={{m}}\,\text{kg}$, $r={{r}}\,\text{m}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: voiman momentti $M$.
2. **Periaate.** Voiman momentti on voiman ja voiman varren tulo. Varsi on akselin kohtisuora etäisyys voiman vaikutussuorasta.
3. **Kaava.** $M=Fr$
4. **Muunnokset.** Massasta saadaan voima painolla $G=mg$.
5. **Sijoitus.** $M=mgr={{m}}\,\text{kg}\cdot{{g}}\,\text{m/s}^{2}\cdot{{r}}\,\text{m}$
6. **Vastaus.** $M={{a}}\,\text{Nm}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: $\dfrac{ {{a}}\,\text{Nm} }{{{r}}\,\text{m}}\approx mg$.

### Virhepalautteet

- `mm-nm-jako`: Voimaa ei jaeta varrella. Momentti on voima kertaa varsi.
- `mm-nm-kaanteinen`: Momentti ei ole varren ja voiman osamäärä. Se on niiden tulo.
- `mm-cm-ei-cm`: Varsi on vielä senttimetreinä. Muunna se metreiksi: $1\,\text{cm}=0{,}01\,\text{m}$.
- `mm-cm-jako`: Voimaa ei jaeta varrella. Momentti on voima kertaa varsi.
- `mm-massa-ilman-g`: Massa ei ole voima. Momenttiin tarvitaan paino $mg$.
- `mm-massa-ilman-r`: Varsi puuttuu. Momentti on voiman ja varren tulo.

### Kaappaukset

390 px:

![Voiman momentti 390 px](kaappaukset/momentti-390.png)

1280 px:

![Voiman momentti 1280 px](kaappaukset/momentti-1280.png)

## Momenttiehto (`fy9-r-momenttiehto`)

### `mt-voima`

**Tilanteet**

- *vipu*: Vaakasuora tanko on tuettu painopisteestään. Vasemmalla puolella, etäisyydellä ${{r1}}\,\text{m}$ tuesta, vaikuttaa voima ${{f1}}\,\text{N}$ alaspäin. Oikealla puolella etäisyydellä ${{r2}}\,\text{m}$ tuesta painetaan alaspäin.
- *keinu*: Vaakasuoralla keinulaudalla, joka on tuettu keskeltään, lapsi painaa lautaa voimalla ${{f1}}\,\text{N}$ etäisyydellä ${{r1}}\,\text{m}$ tuesta. Toisella puolella lautaa painetaan etäisyydellä ${{r2}}\,\text{m}$.
- *orsi*: Orsi on tuettu keskeltään. Vasemmalla puolella etäisyydellä ${{r1}}\,\text{m}$ tuesta riippuu esine, joka vetää orretta voimalla ${{f1}}\,\text{N}$. Oikealle puolelle etäisyydelle ${{r2}}\,\text{m}$ tuesta ripustetaan toinen esine.

**Kysymys:** Kuinka suuri voima tarvitaan toiselle puolelle, jotta tasapaino säilyy vaakasuorassa asennossa?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $F_1={{f1}}\,\text{N}$, $r_1={{r1}}\,\text{m}$, $r_2={{r2}}\,\text{m}$. Kysytty: toisen puolen voima $F_2$.
2. **Periaate.** Tanko on levossa, joten tukipisteen suhteen momenttien summa on nolla. Tangon oma paino ei aiheuta momenttia, koska tanko on tuettu painopisteestään.
3. **Kaava.** $\Sigma M=0$, eli $F_1r_1=F_2r_2$, josta $F_2=\dfrac{F_1r_1}{r_2}$
4. **Muunnokset.** Ei tarvita: voima on newtoneina ja etäisyydet metreinä.
5. **Sijoitus.** $F_2=\dfrac{{{f1}}\,\text{N}\cdot{{r1}}\,\text{m}}{{{r2}}\,\text{m}}$
6. **Vastaus.** $F_2={{a}}\,\text{N}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: ${{a}}\,\text{N}\cdot{{r2}}\,\text{m}\approx F_1r_1$.

### `mt-massa`

**Tilanteet**

- *keinu*: Tasapaksulla, keskeltä tuetulla keinulaudalla istuu lapsi, jonka massa on ${{m1}}\,\text{kg}$, etäisyydellä ${{r1}}\,\text{m}$ tuesta. Toisella puolella, etäisyydellä ${{r2}}\,\text{m}$, on kuorma, ja lauta pysyy vaakasuorassa.
- *vaaka*: Tasapaksun, keskeltä tuetun vaa'an varressa on punnus, jonka massa on ${{m1}}\,\text{kg}$, etäisyydellä ${{r1}}\,\text{m}$ tuesta. Toiselle puolelle etäisyydelle ${{r2}}\,\text{m}$ ripustetaan kappale, ja varsi jää vaakasuoraan.
- *orsi*: Tasapaksulla, keskeltä tuetulla orrella riippuu kassi, jonka massa on ${{m1}}\,\text{kg}$, etäisyydellä ${{r1}}\,\text{m}$ tuesta. Toiselle puolelle etäisyydelle ${{r2}}\,\text{m}$ ripustetaan toinen kassi, ja orsi on vaakasuorassa.

**Kysymys:** Kuinka suuri on toisen kappaleen massa?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $m_1={{m1}}\,\text{kg}$, $r_1={{r1}}\,\text{m}$, $r_2={{r2}}\,\text{m}$. Kysytty: toinen massa $m_2$.
2. **Periaate.** Tanko on levossa, joten tukipisteen suhteen momenttien summa on nolla. Tangon oma paino ei aiheuta momenttia, koska tanko on tuettu painopisteestään.
3. **Kaava.** $m_1gr_1=m_2gr_2$, josta $m_2=\dfrac{m_1r_1}{r_2}$
4. **Muunnokset.** Ei tarvita: massa on kilogrammoina ja etäisyydet metreinä, ja $g$ supistuu pois.
5. **Sijoitus.** $m_2=\dfrac{{{m1}}\,\text{kg}\cdot{{r1}}\,\text{m}}{{{r2}}\,\text{m}}$
6. **Vastaus.** $m_2={{a}}\,\text{kg}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: ${{a}}\,\text{kg}\cdot{{r2}}\,\text{m}\approx m_1r_1$.

### `mt-etaisyys`

**Tilanteet**

- *keinu*: Tasapaksulla, keskeltä tuetulla keinulaudalla lapsi, jonka massa on ${{m1}}\,\text{kg}$, istuu etäisyydellä ${{r1}}\,\text{m}$ tuesta. Aikuinen, jonka massa on ${{m2}}\,\text{kg}$, istuu toiselle puolelle niin, että lauta on vaakasuorassa.
- *orsi*: Tasapaksulla, keskeltä tuetulla orrella riippuu reppu, jonka massa on ${{m1}}\,\text{kg}$, etäisyydellä ${{r1}}\,\text{m}$ tuesta. Toiselle puolelle ripustetaan laukku, jonka massa on ${{m2}}\,\text{kg}$, niin että orsi on vaakasuorassa.
- *kanto*: Tasapaksu lankku on tuettu keskeltä. Toisella puolella on säkki, jonka massa on ${{m1}}\,\text{kg}$, etäisyydellä ${{r1}}\,\text{m}$ tuesta. Toiselle puolelle pannaan säkki, jonka massa on ${{m2}}\,\text{kg}$, niin että lankku pysyy tasapainossa vaakasuorassa.

**Kysymys:** Kuinka kaukana tuesta toisen puolen kuorman pitää olla?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $m_1={{m1}}\,\text{kg}$, $r_1={{r1}}\,\text{m}$, $m_2={{m2}}\,\text{kg}$. Kysytty: etäisyys $r_2$.
2. **Periaate.** Tanko on levossa, joten tukipisteen suhteen momenttien summa on nolla. Tangon oma paino ei aiheuta momenttia, koska tanko on tuettu painopisteestään.
3. **Kaava.** $m_1gr_1=m_2gr_2$, josta $r_2=\dfrac{m_1r_1}{m_2}$
4. **Muunnokset.** Ei tarvita: massat ovat kilogrammoina ja etäisyys metreinä, ja $g$ supistuu pois.
5. **Sijoitus.** $r_2=\dfrac{{{m1}}\,\text{kg}\cdot{{r1}}\,\text{m}}{{{m2}}\,\text{kg}}$
6. **Vastaus.** $r_2={{a}}\,\text{m}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: ${{m2}}\,\text{kg}\cdot{{a}}\,\text{m}\approx m_1r_1$.

### Virhepalautteet

- `mt-voima-vaarin-pain`: Suhde on väärin päin. Momenttiehdossa kummankin puolen voima kerrotaan omalla varrellaan.
- `mt-voima-tulo`: Pelkkä kertolasku ei anna kysyttyä suuretta. Aseta molempien puolten momentit yhtä suuriksi ja ratkaise kysytty suure.
- `mt-massa-vaarin-pain`: Suhde on väärin päin. Momenttiehdossa kummankin puolen voima kerrotaan omalla varrellaan.
- `mt-massa-tulo`: Pelkkä kertolasku ei anna kysyttyä suuretta. Aseta molempien puolten momentit yhtä suuriksi ja ratkaise kysytty suure.
- `mt-etaisyys-vaarin-pain`: Suhde on väärin päin. Momenttiehdossa kummankin puolen voima kerrotaan omalla varrellaan.
- `mt-etaisyys-tulo`: Pelkkä kertolasku ei anna kysyttyä suuretta. Aseta molempien puolten momentit yhtä suuriksi ja ratkaise kysytty suure.

### Kaappaukset

390 px:

![Momenttiehto 390 px](kaappaukset/momenttiehto-390.png)

1280 px:

![Momenttiehto 1280 px](kaappaukset/momenttiehto-1280.png)

## Normaalikiihtyvyys (`fy9-r-normaalikiihtyvyys`)

### `an-ms`

**Tilanteet**

- *karuselli*: Lapsi istuu karusellissa. Nopeus on ${{v}}\,\text{m/s}$ ja radan säde ${{r}}\,\text{m}$.
- *auto*: Auto ajaa kaarteessa. Nopeus on ${{v}}\,\text{m/s}$ ja radan säde ${{r}}\,\text{m}$.
- *luistelija*: Luistelija kiertää kaarretta. Nopeus on ${{v}}\,\text{m/s}$ ja radan säde ${{r}}\,\text{m}$.

**Kysymys:** Laske normaalikiihtyvyys.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $v={{v}}\,\text{m/s}$, $r={{r}}\,\text{m}$. Kysytty: normaalikiihtyvyys $a_\text{n}$.
2. **Periaate.** Ympyräradalla nopeuden suunta muuttuu koko ajan, joten kappaleella on normaalikiihtyvyys, joka osoittaa radan keskipisteeseen.
3. **Kaava.** $a_\text{n}=\dfrac{v^2}{r}$
4. **Muunnokset.** Ei tarvita: nopeus on yksikössä $\text{m/s}$ ja säde metreinä.
5. **Sijoitus.** $a_\text{n}=\dfrac{({{v}}\,\text{m/s})^2}{{{r}}\,\text{m}}$
6. **Vastaus.** $a_\text{n}={{a}}\,\text{m/s}^{2}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: $\sqrt{ {{a}}\,\text{m/s}^{2}\cdot{{r}}\,\text{m}}\approx{{v}}\,\text{m/s}$.

### `an-kmh`

**Tilanteet**

- *auto*: Auto ajaa kaarteessa. Nopeus on ${{v}}\,\text{km/h}$ ja radan säde ${{r}}\,\text{m}$.
- *pyora*: Pyöräilijä ajaa liikenneympyrässä. Nopeus on ${{v}}\,\text{km/h}$ ja radan säde ${{r}}\,\text{m}$.
- *juna*: Juna ajaa radan kaarteessa. Nopeus on ${{v}}\,\text{km/h}$ ja radan säde ${{r}}\,\text{m}$.

**Kysymys:** Laske normaalikiihtyvyys.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $v={{v}}\,\text{km/h}$, $r={{r}}\,\text{m}$. Kysytty: normaalikiihtyvyys $a_\text{n}$.
2. **Periaate.** Ympyräradalla nopeuden suunta muuttuu koko ajan, joten kappaleella on normaalikiihtyvyys, joka osoittaa radan keskipisteeseen.
3. **Kaava.** $a_\text{n}=\dfrac{v^2}{r}$
4. **Muunnokset.** Nopeus muunnetaan yksikköön $\text{m/s}$: $v=\dfrac{ {{v}} }{3{,}6}\,\text{m/s}$.
5. **Sijoitus.** $a_\text{n}=\dfrac{(\frac{ {{v}} }{3{,}6}\,\text{m/s})^2}{{{r}}\,\text{m}}$
6. **Vastaus.** $a_\text{n}={{a}}\,\text{m/s}^{2}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: $3{,}6\cdot\sqrt{a_\text{n}r}\approx{{v}}\,\text{km/h}$, kun $a_\text{n}r$ lasketaan yksikössä $\text{m}^2/\text{s}^2$.

### `an-cm`

**Tilanteet**

- *juna*: Pienoisrautatien veturi ajaa kaarteessa. Nopeus on ${{v}}\,\text{m/s}$ ja radan säde ${{r}}\,\text{cm}$.
- *kiekko*: Pyörivän kiekon reunalle on tehty merkki. Nopeus on ${{v}}\,\text{m/s}$ ja radan säde ${{r}}\,\text{cm}$.
- *pallo*: Narussa pyöritetään palloa. Nopeus on ${{v}}\,\text{m/s}$ ja radan säde ${{r}}\,\text{cm}$.

**Kysymys:** Laske normaalikiihtyvyys.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $v={{v}}\,\text{m/s}$, $r={{r}}\,\text{cm}$. Kysytty: normaalikiihtyvyys $a_\text{n}$.
2. **Periaate.** Ympyräradalla nopeuden suunta muuttuu koko ajan, joten kappaleella on normaalikiihtyvyys, joka osoittaa radan keskipisteeseen.
3. **Kaava.** $a_\text{n}=\dfrac{v^2}{r}$
4. **Muunnokset.** Säde muunnetaan metreiksi: $1\,\text{cm}=0{,}01\,\text{m}$.
5. **Sijoitus.** $a_\text{n}=\dfrac{({{v}}\,\text{m/s})^2}{ {{r}}\cdot0{,}01\,\text{m} }$
6. **Vastaus.** $a_\text{n}={{a}}\,\text{m/s}^{2}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: säde on $ {{r}}\cdot0{,}01\,\text{m}$, ja tulo $a_\text{n}r$ on lähes $v^2=({{v}}\,\text{m/s})^2$.

### Virhepalautteet

- `an-ms-ei-neliota`: Nopeus pitää korottaa toiseen. Normaalikiihtyvyys on verrannollinen nopeuden neliöön.
- `an-ms-tulo`: Säde on jakajana, ei kertojana: mitä suurempi säde, sitä pienempi normaalikiihtyvyys samalla nopeudella.
- `an-kmh-ei-ms`: Nopeus on vielä yksikössä $\text{km/h}$. Muunna se yksikköön $\text{m/s}$ jakamalla luvulla $3{,}6$.
- `an-kmh-ei-neliota`: Nopeus pitää korottaa toiseen. Normaalikiihtyvyys on verrannollinen nopeuden neliöön.
- `an-cm-ei-m`: Säde on vielä senttimetreinä. Muunna se metreiksi: $1\,\text{cm}=0{,}01\,\text{m}$.
- `an-cm-ei-neliota`: Nopeus pitää korottaa toiseen. Normaalikiihtyvyys on verrannollinen nopeuden neliöön.

### Kaappaukset

390 px:

![Normaalikiihtyvyys 390 px](kaappaukset/normaalikiihtyvyys-390.png)

1280 px:

![Normaalikiihtyvyys 1280 px](kaappaukset/normaalikiihtyvyys-1280.png)

