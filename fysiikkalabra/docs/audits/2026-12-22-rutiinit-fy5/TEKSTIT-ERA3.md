# FY5:n rutiiniharjoitukset: hyväksyttävät suomenkieliset tekstit ja kuvat (työjono 103.5)

Tekstit on poimittu sanasta sanaan tiedostoista `content/fi/FY5/rutiinit/`. `{{m}}`, `{{a}}` jne. ovat paikkoja, joihin sivu arpoo luvun (`{{a}}` on vastaus, `{{sn}}` merkitsevien numeroiden määrä). Englanninkieliset ja selkosuomen tekstit noudattavat näitä. Kunkin variantin lopussa on yksi esimerkkirivi vastauksineen; luvut ovat pohjan käsin laskettujen testien ensimmäinen rivi.

Erän 3 seitsemän pohjaa ovat läpäisseet kolme katselmointia.

Uudet tyypit [AIHEET-ERA3.md](AIHEET-ERA3.md):n numerot 1, 2, 3, 5, 6, 7 ja 8.

## Vahvistava vai heikentävä (`fy5-r-interferenssi`, luku fy5-12)

### vahvistava

- Tilanne: Kaksi samassa vaiheessa värähtelevää lähdettä lähettää aaltoja, joiden aallonpituus on ${{l}}\,\text{m}$. Piste P on $s_1={{s1}}\,\text{m}$ päässä lähteestä $S_1$ ja $s_2={{s2}}\,\text{m}$ päässä lähteestä $S_2$.
- Kysymys: Millainen interferenssi pisteessä P on?
- Kuvan vaihtoehtoinen teksti: Kaksi lähdettä S1 ja S2 ja piste P, etäisyydet s1 ja s2 niistä pisteeseen P.

![Kaksi lähdettä S1 ja S2 ja piste P, etäisyydet s1 ja s2 niistä pisteeseen P.](../../../assets/pics/fy5/rutiini-interferenssi.png)

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $s_1={{s1}}\,\text{m}$, $s_2={{s2}}\,\text{m}$, $\lambda={{l}}\,\text{m}$. Kysytty: interferenssin tyyppi.
2. **Periaate.** Tyypin ratkaisee matkaero $\Delta s$ aallonpituuksina.
3. **Kaava.** $\Delta s=|s_1-s_2|$; vahvistava, kun $\Delta s=n\lambda$, ja heikentävä, kun $\Delta s=\left(n+\tfrac{1}{2}\right)\lambda$ ($n=0,1,2,\dots$).
4. **Muunnokset.** Muunnoksia ei tarvita.
5. **Sijoitus.** $\dfrac{\Delta s}{\lambda}=\dfrac{ |{{s1}}\,\text{m}-{{s2}}\,\text{m}| }{ {{l}}\,\text{m} }$
6. **Vastaus.** Interferenssi on vahvistava: osamäärä on kokonaisluku.
7. **Järkevyys.** Aallot saapuvat samassa vaiheessa, harja harjan kanssa.

Vaihtoehdot: vahvistava, heikentävä.

**Esimerkki:** s1 = 3,90 m, s2 = 2,10 m, l = 0,900 m. **Vastaus: vahvistava.**

### heikentava

- Tilanne: Kaksi samassa vaiheessa värähtelevää lähdettä lähettää aaltoja, joiden aallonpituus on ${{l}}\,\text{m}$. Piste P on $s_1={{s1}}\,\text{m}$ päässä lähteestä $S_1$ ja $s_2={{s2}}\,\text{m}$ päässä lähteestä $S_2$.
- Kysymys: Millainen interferenssi pisteessä P on?
- Kuvan vaihtoehtoinen teksti: Kaksi lähdettä S1 ja S2 ja piste P, etäisyydet s1 ja s2 niistä pisteeseen P.

![Kaksi lähdettä S1 ja S2 ja piste P, etäisyydet s1 ja s2 niistä pisteeseen P.](../../../assets/pics/fy5/rutiini-interferenssi.png)

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $s_1={{s1}}\,\text{m}$, $s_2={{s2}}\,\text{m}$, $\lambda={{l}}\,\text{m}$. Kysytty: interferenssin tyyppi.
2. **Periaate.** Tyypin ratkaisee matkaero $\Delta s$ aallonpituuksina.
3. **Kaava.** $\Delta s=|s_1-s_2|$; vahvistava, kun $\Delta s=n\lambda$, ja heikentävä, kun $\Delta s=\left(n+\tfrac{1}{2}\right)\lambda$ ($n=0,1,2,\dots$).
4. **Muunnokset.** Muunnoksia ei tarvita.
5. **Sijoitus.** $\dfrac{\Delta s}{\lambda}=\dfrac{ |{{s1}}\,\text{m}-{{s2}}\,\text{m}| }{ {{l}}\,\text{m} }$
6. **Vastaus.** Interferenssi on heikentävä: osamäärä on kokonaisluku ja puoli.
7. **Järkevyys.** Aallot saapuvat vastakkaisissa vaiheissa, harja pohjan kanssa.

Vaihtoehdot: vahvistava, heikentävä.

**Esimerkki:** s1 = 3,90 m, s2 = 2,55 m, l = 0,900 m. **Vastaus: heikentävä.**

### Palautteet tyypillisiin virheisiin

- `vaarin`: Laske matkaero ja jaa se aallonpituudella: kokonaisluku tarkoittaa vahvistavaa, kokonaisluku ja puoli heikentävää.

## Järistyksen etäisyys (`fy5-r-jarjistys`, luku fy5-17)

### asema

- Tilanne: Maanjäristyksen P-aallot etenevät nopeudella ${{vP}}\,\text{km/s}$ ja S-aallot nopeudella ${{vS}}\,\text{km/s}$. Seismografi havaitsee S-aallot ${{dt}}\,\text{s}$ P-aaltojen jälkeen.
- Kysymys: Kuinka kaukana mittausasema on järistyksen alkukohdasta?
- Kuvan vaihtoehtoinen teksti: Maan pinta: järistyksen alkukohta tähtenä, mittausasema ja niiden välinen etäisyys d.

![Maan pinta: järistyksen alkukohta tähtenä, mittausasema ja niiden välinen etäisyys d.](../../../assets/pics/fy5/rutiini-jarjistys.png)

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $v_\text{P}={{vP}}\,\text{km/s}$, $v_\text{S}={{vS}}\,\text{km/s}$, $\Delta t={{dt}}\,\text{s}$. Kysytty: etäisyys $d$
2. **Periaate.** Molemmat aallot kulkevat saman matkan $d$ tasaisella nopeudella, ja hitaampi S-aalto myöhästyy.
3. **Kaava.** $\Delta t=\dfrac{d}{v_\text{S}}-\dfrac{d}{v_\text{P}}$, $d=\dfrac{v_\text{P}v_\text{S}}{v_\text{P}-v_\text{S}}\,\Delta t$
4. **Muunnokset.** Muunnoksia ei tarvita: nopeudet ovat yksikössä $\text{km/s}$, joten etäisyys saadaan kilometreinä.
5. **Sijoitus.** $d=\dfrac{ {{vP}}\,\text{km/s}\cdot{{vS}}\,\text{km/s} }{ {{vP}}\,\text{km/s}-{{vS}}\,\text{km/s} }\cdot{{dt}}\,\text{s}$
6. **Vastaus.** $d={{a}}\,\text{km}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Mitä pidempi aikaero, sitä kauempana järistys on.

**Esimerkki:** vP = 6,00 km/s, vS = 3,50 km/s, dt = 24,5 s. **Vastaus: 206 km.** Virhearvot: vain-s → 85,8, erotus → 61,3.

### Palautteet tyypillisiin virheisiin

- `vain-s`: $v_\text{S}\Delta t$ ei ole etäisyys: $\Delta t$ on aikojen erotus, ei S-aallon kulkuaika.
- `erotus`: Nopeuksien erotus kertaa aikaero ei ole matka. Lähde yhtälöstä $\Delta t=\dfrac{d}{v_\text{S}}-\dfrac{d}{v_\text{P}}$.

## Jousivakio venymästä (`fy5-r-jousivakio`, luku fy5-8)

### punnus

- Tilanne: Jouseen ripustetaan punnus, jonka massa on ${{m}}\,\text{kg}$. Jousi venyy ${{dl}}\,\text{cm}$ lepopituudestaan.
- Kysymys: Mikä on jousivakio?
- Kuvan vaihtoehtoinen teksti: Kaksi jousta roikkuu tuesta. Toiseen on ripustettu punnus m, ja tämä jousi on venynyt pituuden Δl verran enemmän.

![Kaksi jousta roikkuu tuesta. Toiseen on ripustettu punnus m, ja tämä jousi on venynyt pituuden Δl verran enemmän.](../../../assets/pics/fy5/rutiini-jousivakio.png)

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $m={{m}}\,\text{kg}$, $\Delta l={{dl}}\,\text{cm}$, $g=9{,}81\,\text{m/s}^2$. Kysytty: jousivakio $k$
2. **Periaate.** Punnus on levossa, joten jousivoima on yhtä suuri kuin paino.
3. **Kaava.** $k\Delta l=mg$, $k=\dfrac{mg}{\Delta l}$
4. **Muunnokset.** Venymä metreiksi: $1\,\text{cm}=10^{-2}\,\text{m}$
5. **Sijoitus.** $k=\dfrac{ {{m}}\,\text{kg}\cdot9{,}81\,\text{m/s}^2 }{ {{dl}}\cdot10^{-2}\,\text{m} }$
6. **Vastaus.** $k={{a}}\,\text{N/m}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Jäykkä jousi venyy vähän, joten sen jousivakio on suuri.

**Esimerkki:** m = 0,350 kg, dl = 8,40 cm, g = 9,81 m/s^2. **Vastaus: 40,9 N/m.** Virhearvot: massa → 4,17, cm → 0,409.

### Palautteet tyypillisiin virheisiin

- `massa`: Jousivoima on yhtä suuri kuin paino $mg$, ei massa.
- `cm`: Muunna venymä senttimetreistä metreiksi.

## Suurin nopeus kaarteessa (`fy5-r-kaarrenopeus`, luku fy5-4)

### ms

- Tilanne: Auto ajaa vaakasuoran tien kaarteessa. Kaarteen säde on ${{r}}\,\text{m}$ ja renkaiden ja tien välinen lepokitkakerroin $\mu_0={{mu}}$.
- Kysymys: Mikä on suurin nopeus, jolla auto pysyy kaarteessa?
- Kuvan vaihtoehtoinen teksti: Tien kaarre ylhäältä: auto kaarella ja kaarteen keskipisteestä piirretty säde r.

![Tien kaarre ylhäältä: auto kaarella ja kaarteen keskipisteestä piirretty säde r.](../../../assets/pics/fy5/rutiini-kaarre.png)

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $r={{r}}\,\text{m}$, $\mu_0={{mu}}$, $g=9{,}81\,\text{m/s}^2$. Kysytty: suurin nopeus $v$
2. **Periaate.** Lepokitka antaa autolle normaalikiihtyvyyden. Suurimmalla nopeudella lepokitka on täysin kehittynyt, ja tien tukivoima on $N=mg$
3. **Kaava.** $\mu_0 mg=m\dfrac{v^2}{r}$, $v=\sqrt{\mu_0 gr}$
4. **Muunnokset.** Muunnoksia ei tarvita.
5. **Sijoitus.** $v=\sqrt{ {{mu}}\cdot9{,}81\,\text{m/s}^2\cdot{{r}}\,\text{m} }$
6. **Vastaus.** $v={{a}}\,\text{m/s}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Massa supistuu pois. Liukas tie tai tiukka kaarre pienentää suurinta nopeutta.

**Esimerkki:** mu = 0,450 1, r = 65,0 m, g = 9,81 m/s^2. **Vastaus: 16,9 m/s.** Virhearvot: ilman-juurta → 287, ilman-g → 5,41.

### kmh

- Tilanne: Auto ajaa vaakasuoran tien kaarteessa. Kaarteen säde on ${{r}}\,\text{m}$ ja renkaiden ja tien välinen lepokitkakerroin $\mu_0={{mu}}$.
- Kysymys: Mikä on suurin nopeus, jolla auto pysyy kaarteessa? Anna vastaus yksikössä $\text{km/h}$.
- Kuvan vaihtoehtoinen teksti: Tien kaarre ylhäältä: auto kaarella ja kaarteen keskipisteestä piirretty säde r.

![Tien kaarre ylhäältä: auto kaarella ja kaarteen keskipisteestä piirretty säde r.](../../../assets/pics/fy5/rutiini-kaarre.png)

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $r={{r}}\,\text{m}$, $\mu_0={{mu}}$, $g=9{,}81\,\text{m/s}^2$. Kysytty: suurin nopeus $v$
2. **Periaate.** Lepokitka antaa autolle normaalikiihtyvyyden. Suurimmalla nopeudella lepokitka on täysin kehittynyt, ja tien tukivoima on $N=mg$
3. **Kaava.** $\mu_0 mg=m\dfrac{v^2}{r}$, $v=\sqrt{\mu_0 gr}$
4. **Muunnokset.** Lopuksi $1\,\text{m/s}=3{,}6\,\text{km/h}$
5. **Sijoitus.** $v=\sqrt{ {{mu}}\cdot9{,}81\,\text{m/s}^2\cdot{{r}}\,\text{m} }\cdot\dfrac{3{,}6\,\text{km/h}}{1\,\text{m/s}}$
6. **Vastaus.** $v={{a}}\,\text{km/h}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Massa supistuu pois. Liukas tie tai tiukka kaarre pienentää suurinta nopeutta.

**Esimerkki:** mu = 0,450 1, r = 65,0 m, g = 9,81 m/s^2. **Vastaus: 61,0 km/h.** Virhearvot: ei-muunnosta → 16,9, ilman-juurta-kmh → 1030.

### Palautteet tyypillisiin virheisiin

- `ilman-juurta`: Ratkaise $v^2$ ja ota neliöjuuri.
- `ilman-juurta-kmh`: Ratkaise $v^2$ ja ota neliöjuuri ennen yksikönmuunnosta.
- `ilman-g`: Lepokitka on $\mu_0 mg$, joten juuren alla on myös $g$.
- `ei-muunnosta`: Tulos on yksikössä $\text{m/s}$. Muunna se: $1\,\text{m/s}=3{,}6\,\text{km/h}$.

## Melualtistuksen vertailuaika (`fy5-r-melualtistus`, luku fy5-16)

### aika

- Tilanne: Melutaso työntekijän korvan kohdalla on $L={{L}}\,\text{dB(A)}$. Ylempi toiminta-arvo $85\,\text{dB(A)}$ vastaa kahdeksan tunnin altistusta, ja jokainen $3\,\text{dB}$:n nousu puolittaa ajan.
- Kysymys: Kuinka pitkä on vertailuaika tällä melutasolla?

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $L={{L}}\,\text{dB(A)}$, $L_0=85\,\text{dB(A)}$, $t_0=8\,\text{h}$. Kysytty: vertailuaika $t_\text{v}$
2. **Periaate.** Jokainen $3\,\text{dB}$:n lisäys kaksinkertaistaa äänen energian, joten sama annos täyttyy puolessa ajassa.
3. **Kaava.** $n=\dfrac{L-L_0}{3\,\text{dB}}$, $t_\text{v}=\dfrac{t_0}{2^{n}}$
4. **Muunnokset.** Tunnit minuuteiksi: $8\,\text{h}=480\,\text{min}$
5. **Sijoitus.** $t_\text{v}=\dfrac{480\,\text{min}}{2^{({{L}}-85)/3}}$
6. **Vastaus.** $t_\text{v}={{a}}\,\text{min}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Aika on alle kahdeksan tuntia, koska taso ylittää $85\,\text{dB(A)}$

**Esimerkki:** L = 96,5 dB, lraja = 85,0 dB, dd = 3,00 dB, tnorm = 8,00 h. **Vastaus: 33,7 min.** Virhearvot: jaettu-n → 125, ilman-askelta → 0,166.

### Palautteet tyypillisiin virheisiin

- `jaettu-n`: Aika puolittuu $n$ kertaa, joten jaetaan luvulla $2^n$, ei luvulla $n$.
- `ilman-askelta`: Yksi puolitus vastaa $3\,\text{dB}$: laske ensin $n=(L-L_0)/3\,\text{dB}$.

## Vinon voiman momentti (`fy5-r-momentti`, luku fy5-1)

### tanko

- Tilanne: Voima ${{F}}\,\text{N}$ vaikuttaa tangon päähän, ${{d}}\,\text{m}$:n etäisyydellä kiertoakselista. Voima muodostaa tangon kanssa kulman $\alpha={{al}}^\circ$.
- Kysymys: Kuinka suuri on voiman momentti kiertoakselin suhteen?
- Kuvan vaihtoehtoinen teksti: Tanko, jonka vasemmassa päässä on kiertoakseli. Voima F vaikuttaa tangon oikeaan päähän kulmassa α, ja d on matka akselilta voiman vaikutuspisteeseen.

![Tanko, jonka vasemmassa päässä on kiertoakseli. Voima F vaikuttaa tangon oikeaan päähän kulmassa α, ja d on matka akselilta voiman vaikutuspisteeseen.](../../../assets/pics/fy5/rutiini-momentti.png)

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $F={{F}}\,\text{N}$, $d={{d}}\,\text{m}$, $\alpha={{al}}^\circ$. Kysytty: momentti $M$
2. **Periaate.** Voiman varsi $r$ on akselin kohtisuora etäisyys voiman vaikutussuorasta, $r=d\sin\alpha$
3. **Kaava.** $M=Fr=Fd\sin\alpha$
4. **Muunnokset.** Muunnoksia ei tarvita. Aseta laskin astetilaan.
5. **Sijoitus.** $M={{F}}\,\text{N}\cdot{{d}}\,\text{m}\cdot\sin {{al}}^\circ$
6. **Vastaus.** $M={{a}}\,\text{Nm}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Vino voima vääntää vähemmän kuin kohtisuora, joten $M<Fd$

**Esimerkki:** F = 85,0 N, d = 0,320 m, al = 55,0 °. **Vastaus: 22,3 N*m.** Virhearvot: ilman-sin → 27,2, kosini → 15,6.

### Palautteet tyypillisiin virheisiin

- `ilman-sin`: Varsi ei ole $d$, koska voima on vino. Varsi on $d\sin\alpha$.
- `kosini`: Varsi on $d\sin\alpha$, ei $d\cos\alpha$.

## Värähtelijän paikka hetkellä t (`fy5-r-paikka`, luku fy5-7)

### sini

- Tilanne: Kappale värähtelee harmonisesti. Amplitudi on ${{A}}\,\text{cm}$ ja jaksonaika ${{T}}\,\text{s}$. Hetkellä $t=0$ kappale on tasapainoasemassa ja liikkuu positiiviseen suuntaan.
- Kysymys: Kuinka suuri on kappaleen poikkeama tasapainoasemasta hetkellä $t={{t}}\,\text{s}$?

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $A={{A}}\,\text{cm}$, $T={{T}}\,\text{s}$, $t={{t}}\,\text{s}$. Kysytty: poikkeama $x$
2. **Periaate.** Kun liike alkaa tasapainoasemasta positiiviseen suuntaan, paikka on ajan sinifunktio.
3. **Kaava.** $x=A\sin\left(\dfrac{2\pi t}{T}\right)$
4. **Muunnokset.** Muunnoksia ei tarvita. Aseta laskin radiaanitilaan.
5. **Sijoitus.** $x={{A}}\,\text{cm}\cdot\sin\left(\dfrac{2\pi\cdot{{t}}\,\text{s}}{ {{T}}\,\text{s} }\right)$
6. **Vastaus.** $x={{a}}\,\text{cm}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Poikkeama ei voi olla suurempi kuin amplitudi.

**Esimerkki:** A = 6,50 cm, T = 2,40 s, t = 0,370 s. **Vastaus: 5,36 cm.** Virhearvot: asteet → 0,110, ilman-kaksipii → 0,998.

### Palautteet tyypillisiin virheisiin

- `asteet`: Laskin on astetilassa. Kulma $\dfrac{2\pi t}{T}$ on radiaaneina, joten vaihda laskin radiaanitilaan.
- `ilman-kaksipii`: Sinin sisällä on kulma $\dfrac{2\pi t}{T}$, ei pelkkä $\dfrac{t}{T}$.
