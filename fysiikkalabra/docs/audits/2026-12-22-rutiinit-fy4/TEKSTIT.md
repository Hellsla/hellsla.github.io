# FY4:n rutiinipohjat: kaikki tekstit (suomi)

Yhdeksän pohjaa (työjono 103.4, vaihe 2). Katselmoinnit: ks. PR:n kuvaus. Tyypit 5 (kalteva taso), 6 (kitkakerroin) ja 10 (nopeus energiasta) sekä tyypin 3 aikavariantti odottavat generaattorin lisäyksiä.

Muut kielet: `TEKSTIT-en.md`, `TEKSTIT-fi-easy.md`. Esimerkki on yksi arvottu rivi; `{{…}}` tarkoittaa arvottua lukua.

## Nopeus (t, x)-kuvaajasta (`fy4-r-kuvaajanopeus`)

### Variantti `paikka`

![(t, x)-kuvaaja, jossa on kaksi suoraa. Kärry A lähtee hetkellä 0 s paikasta 0 m ja on hetkellä 10 s paikassa 60 m. Kärry B lähtee paikasta 40 m ja on hetkellä 10 s paikassa 20 m.](../../../assets/pics/fy4/rutiini-nopeuskuvaaja.webp)

**Kuvan vaihtoehtoinen teksti:** (t, x)-kuvaaja, jossa on kaksi suoraa. Kärry A lähtee hetkellä 0 s paikasta 0 m ja on hetkellä 10 s paikassa 60 m. Kärry B lähtee paikasta 40 m ja on hetkellä 10 s paikassa 20 m.

**Esimerkki:** Kuvassa on kahden kärryn $(t, x)$-kuvaaja. Kärry A jatkaa samalla nopeudella myös kuvan jälkeen. Missä kärry A on hetkellä $t=15{,}0\,\text{s}$?

**Vastaus:** 90,0 m

**Tilanteet:**

- *: Kuvassa on kahden kärryn $(t, x)$-kuvaaja. Kärry A jatkaa samalla nopeudella myös kuvan jälkeen.

**Kysymys:** Missä kärry A on hetkellä $t={{t}}\,\text{s}$?

**Ratkaisu:**

1. **Annettu ja kysytty.** Annettu: kuvaaja ja hetki $t={{t}}\,\text{s}$. Kysytty: kärryn A paikka $x$ tällä hetkellä.
2. **Periaate.** Kärry A liikkuu tasaisesti, koska sen kuvaaja on suora. Suoran kulmakerroin on kärryn nopeus, ja kärry lähtee origosta.
3. **Kaava.** $v=\dfrac{\Delta x}{\Delta t}$ ja $x=vt$.
4. **Muunnokset.** Ei tarvita. Kuvaajalta luetaan pisteet $(0\,\text{s};\,0\,\text{m})$ ja $(10\,\text{s};\,60\,\text{m})$, joten $v=\dfrac{60\,\text{m}}{10\,\text{s}}=6{,}0\,\text{m/s}$.
5. **Sijoitus.** $x=vt=6{,}0\,\text{m/s}\cdot {{t}}\,\text{s}$
6. **Vastaus.** $x={{a}}\,\text{m}$. Kuvaajan lukemat tulkitaan tarkoiksi, joten vastauksessa on yhtä monta merkitsevää numeroa kuin hetkessä, {{sn}}.
7. **Järkevyys.** Kärry on hetkellä $10\,\text{s}$ paikassa $60\,\text{m}$, ja myöhemmin se on kauempana origosta. Tulos on tätä suurempi.

### Variantti `hetki`

![(t, x)-kuvaaja, jossa on kaksi suoraa. Kärry A lähtee hetkellä 0 s paikasta 0 m ja on hetkellä 10 s paikassa 60 m. Kärry B lähtee paikasta 40 m ja on hetkellä 10 s paikassa 20 m.](../../../assets/pics/fy4/rutiini-nopeuskuvaaja.webp)

**Kuvan vaihtoehtoinen teksti:** (t, x)-kuvaaja, jossa on kaksi suoraa. Kärry A lähtee hetkellä 0 s paikasta 0 m ja on hetkellä 10 s paikassa 60 m. Kärry B lähtee paikasta 40 m ja on hetkellä 10 s paikassa 20 m.

**Esimerkki:** Kuvassa on kahden kärryn $(t, x)$-kuvaaja. Kärry B jatkaa samalla nopeudella myös kuvan jälkeen. Millä hetkellä kärry B on paikassa $x=10{,}0\,\text{m}$?

**Vastaus:** 15,0 s

**Tilanteet:**

- *: Kuvassa on kahden kärryn $(t, x)$-kuvaaja. Kärry B jatkaa samalla nopeudella myös kuvan jälkeen.

**Kysymys:** Millä hetkellä kärry B on paikassa $x={{x}}\,\text{m}$?

**Ratkaisu:**

1. **Annettu ja kysytty.** Annettu: kuvaaja ja paikka $x={{x}}\,\text{m}$. Kysytty: hetki $t$, jolloin kärry B on tässä paikassa.
2. **Periaate.** Kärry B liikkuu tasaisesti, koska sen kuvaaja on suora. Se lähtee paikasta $x_0$ ja kulkee kohti origoa, joten paikka pienenee.
3. **Kaava.** $x=x_0-vt$, josta $t=\dfrac{x_0-x}{v}$.
4. **Muunnokset.** Ei tarvita. Kuvaajalta luetaan $x_0=40\,\text{m}$ ja piste $(10\,\text{s};\,20\,\text{m})$, joten B:n nopeuden itseisarvo on $v=\dfrac{40\,\text{m}-20\,\text{m}}{10\,\text{s}}=2{,}0\,\text{m/s}$.
5. **Sijoitus.** $t=\dfrac{40\,\text{m}-{{x}}\,\text{m}}{2{,}0\,\text{m/s}}$
6. **Vastaus.** $t={{a}}\,\text{s}$. Kuvaajan lukemat tulkitaan tarkoiksi, joten vastauksessa on {{sn}} merkitsevää numeroa kuten annetussa paikassa.
7. **Järkevyys.** Kärry on hetkellä $10\,\text{s}$ paikassa $20\,\text{m}$. Kysytty paikka on lähempänä origoa, joten hetki on myöhäisempi kuin $10\,\text{s}$.

### Virhepalautteet

- `kv-ruutu`: Nopeudeksi on luettu ruudun korkeus. Nopeus on suoran kulmakerroin $v=\Delta x/\Delta t$: lue kaksi pistettä ja jaa paikan muutos ajan muutoksella.
- `kv-loppupiste`: Tämä on kärryn paikka kuvan viimeisellä hetkellä. Kärry jatkaa samaa liikettä, joten jatka suoraa kysyttyyn hetkeen.
- `kv-alkupaikka`: Jaoit paikan nopeudella. Se pätee vain, kun kappale lähtee origosta. Kärry B lähtee paikasta $x_0$, joten ota se huomioon yhtälössä $x=x_0-vt$.
- `kv-ruutunopeus`: Nopeudeksi on luettu ruudun korkeus. Nopeus on suoran kulmakerroin: paikan muutos kahden pisteen välillä jaettuna ajan muutoksella.
- `kv-merkki`: Laskit alkupaikan ja paikan summan. Kärry B kulkee kohti origoa, joten paikka pienenee: kuljettu matka on alkupaikan ja nykyisen paikan erotus.

## Kahden kappaleen kohtaaminen (`fy4-r-kohtaaminen`)

### Variantti `kohti`

**Esimerkki:** Suoralla juoksuradalla kaksi juoksijaa on $120\,\text{m}$ päässä toisistaan. He juoksevat samaan aikaan toisiaan kohti nopeuksilla $5{,}00\,\text{m/s}$ ja $3{,}00\,\text{m/s}$. Kuinka pitkä aika kuluu kohtaamiseen?

**Vastaus:** 15,0 s

**Tilanteet:**

- juoksijat: Suoralla juoksuradalla kaksi juoksijaa on ${{d}}\,\text{m}$ päässä toisistaan. He juoksevat samaan aikaan toisiaan kohti nopeuksilla ${{v1}}\,\text{m/s}$ ja ${{v2}}\,\text{m/s}$.
- pyorailijat: Suoralla pyörätiellä kaksi pyöräilijää on ${{d}}\,\text{m}$ päässä toisistaan. He polkevat samaan aikaan toisiaan kohti nopeuksilla ${{v1}}\,\text{m/s}$ ja ${{v2}}\,\text{m/s}$.
- veneet: Kaksi kilpasoutuvenettä on tyynellä järvellä ${{d}}\,\text{m}$ päässä toisistaan. Ne soutavat samaan aikaan toisiaan kohti nopeuksilla ${{v1}}\,\text{m/s}$ ja ${{v2}}\,\text{m/s}$.

**Kysymys:** Kuinka pitkä aika kuluu kohtaamiseen?

**Ratkaisu:**

1. **Annettu ja kysytty.** Annettu: välimatka $d={{d}}\,\text{m}$, nopeudet $v_1={{v1}}\,\text{m/s}$ ja $v_2={{v2}}\,\text{m/s}$. Kysytty: aika $t$.
2. **Periaate.** Kappaleet kohtaavat, kun ne ovat samassa paikassa samalla hetkellä. Valitaan origo ensimmäisen lähtöpaikkaan ja positiivinen suunta toista kohti.
3. **Kaava.** $x_1=v_1t$ ja $x_2=d-v_2t$. Kohtaamisessa $x_1=x_2$, joten $v_1t=d-v_2t$ eli $t=\dfrac{d}{v_1+v_2}$.
4. **Muunnokset.** Ei tarvita: yksiköt ovat $\text{m}$ ja $\text{m/s}$.
5. **Sijoitus.** $t=\dfrac{{{d}}\,\text{m}}{{{v1}}\,\text{m/s}+{{v2}}\,\text{m/s}}$
6. **Vastaus.** $t={{a}}\,\text{s}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Toisiaan kohti liikuttaessa välimatka lyhenee nopeuksien summan verran sekunnissa, joten aika on lyhyempi kuin yksin liikkuvalla kappaleella.

### Variantti `saavutus`

**Esimerkki:** Suoralla juoksuradalla nopeampi juoksija on $120\,\text{m}$ hitaamman takana. Molemmat juoksevat samaan suuntaan: nopeampi nopeudella $5{,}00\,\text{m/s}$ ja hitaampi nopeudella $3{,}00\,\text{m/s}$. Kuinka pitkässä ajassa nopeampi saavuttaa hitaamman?

**Vastaus:** 60,0 s

**Tilanteet:**

- juoksijat: Suoralla juoksuradalla nopeampi juoksija on ${{d}}\,\text{m}$ hitaamman takana. Molemmat juoksevat samaan suuntaan: nopeampi nopeudella ${{v1}}\,\text{m/s}$ ja hitaampi nopeudella ${{v2}}\,\text{m/s}$.
- pyorailijat: Suoralla tiellä nopeampi pyöräilijä on ${{d}}\,\text{m}$ hitaamman takana. Molemmat polkevat samaan suuntaan: nopeampi nopeudella ${{v1}}\,\text{m/s}$ ja hitaampi nopeudella ${{v2}}\,\text{m/s}$.
- veneet: Tyynellä järvellä nopeampi vene on ${{d}}\,\text{m}$ hitaamman takana. Molemmat kulkevat samaan suuntaan: nopeampi nopeudella ${{v1}}\,\text{m/s}$ ja hitaampi nopeudella ${{v2}}\,\text{m/s}$.

**Kysymys:** Kuinka pitkässä ajassa nopeampi saavuttaa hitaamman?

**Ratkaisu:**

1. **Annettu ja kysytty.** Annettu: välimatka $d={{d}}\,\text{m}$, nopeudet $v_1={{v1}}\,\text{m/s}$ ja $v_2={{v2}}\,\text{m/s}$. Kysytty: aika $t$.
2. **Periaate.** Takana tuleva saavuttaa edellä kulkevan, kun ne ovat samassa paikassa samalla hetkellä. Valitaan origo takana kulkevan lähtöpaikkaan ja positiivinen suunta liikesuuntaan.
3. **Kaava.** $x_1=v_1t$ ja $x_2=d+v_2t$. Saavutushetkellä $x_1=x_2$, joten $v_1t=d+v_2t$ eli $t=\dfrac{d}{v_1-v_2}$.
4. **Muunnokset.** Ei tarvita: yksiköt ovat $\text{m}$ ja $\text{m/s}$.
5. **Sijoitus.** $t=\dfrac{{{d}}\,\text{m}}{{{v1}}\,\text{m/s}-{{v2}}\,\text{m/s}}$
6. **Vastaus.** $t={{a}}\,\text{s}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Välimatka lyhenee vain nopeuksien erotuksen verran sekunnissa, joten saavuttaminen kestää kauemmin kuin matka $d$ nopeamman omalla nopeudella.

### Virhepalautteet

- `ko-vahennys`: Vähensit nopeudet toisistaan. Kun kappaleet liikkuvat toisiaan kohti, välimatka lyhenee kummankin liikkeen vuoksi, joten nopeudet lasketaan yhteen.
- `ko-yksinopeus`: Käytit vain yhtä nopeutta. Myös toinen kappale liikkuu, joten sen nopeus on otettava mukaan.
- `sa-summa`: Laskit nopeudet yhteen. Kun molemmat kulkevat samaan suuntaan, edellä kulkeva pakenee, joten välimatka lyhenee vain nopeuksien erotuksen verran.
- `sa-yksinopeus`: Käytit vain nopeamman nopeutta. Edellä kulkeva liikkuu koko ajan eteenpäin, joten sen nopeus on otettava mukaan.

## Kiihtyvän liikkeen matka (`fy4-r-kiihtyva-matka`)

### Variantti `alkunopeus`

![Kaaviokuva (t, v)-koordinaatistossa: nopeus kasvaa suoraviivaisesti arvosta v₀ arvoon v ajassa t. Kuvaajan alle jäävä ala on väritetty.](../../../assets/pics/fy4/rutiini-matka.webp)

**Kuvan vaihtoehtoinen teksti:** Kaaviokuva (t, v)-koordinaatistossa: nopeus kasvaa suoraviivaisesti arvosta v₀ arvoon v ajassa t. Kuvaajan alle jäävä ala on väritetty.

**Esimerkki:** Auton nopeus on $4{,}00\,\text{m/s}$, ja se kiihdyttää tasaisesti kiihtyvyydellä $1{,}50\,\text{m/s}^2$ ajan $6{,}00\,\text{s}$. Kuinka pitkän matkan se kulkee tänä aikana?

**Vastaus:** 51,0 m

**Tilanteet:**

- auto: Auton nopeus on ${{v0}}\,\text{m/s}$, ja se kiihdyttää tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$ ajan ${{t}}\,\text{s}$.
- pyora: Pyöräilijän nopeus on ${{v0}}\,\text{m/s}$, ja hän kiihdyttää tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$ ajan ${{t}}\,\text{s}$.
- raitiovaunu: Raitiovaunun nopeus on ${{v0}}\,\text{m/s}$, ja se kiihdyttää tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$ ajan ${{t}}\,\text{s}$.

**Kysymys:** Kuinka pitkän matkan se kulkee tänä aikana?

**Ratkaisu:**

1. **Annettu ja kysytty.** Annettu: alkunopeus $v_0={{v0}}\,\text{m/s}$, kiihtyvyys $a={{acc}}\,\text{m/s}^2$ ja aika $t={{t}}\,\text{s}$. Kysytty: matka $s$.
2. **Periaate.** Tasaisesti kiihtyvässä liikkeessä matka on $(t, v)$-kuvaajan alle jäävä ala: alkunopeuden suorakulmio ja nopeuden kasvun kolmio.
3. **Kaava.** $s=v_0t+\dfrac{1}{2}at^2$
4. **Muunnokset.** Ei tarvita: arvot ovat jo yksiköissä $\text{m/s}$, $\text{m/s}^2$ ja $\text{s}$.
5. **Sijoitus.** $s={{v0}}\,\text{m/s}\cdot {{t}}\,\text{s}+\dfrac{1}{2}\cdot {{acc}}\,\text{m/s}^2\cdot({{t}}\,\text{s})^2$
6. **Vastaus.** $s={{a}}\,\text{m}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Kiihtyvä kappale ehtii pidemmälle kuin se, joka pitää alkunopeutensa, joten tuloksen on oltava suurempi kuin $v_0t$.

### Variantti `levosta`

**Esimerkki:** Auto lähtee levosta ja kiihdyttää tasaisesti kiihtyvyydellä $2{,}00\,\text{m/s}^2$ ajan $5{,}00\,\text{s}$. Kuinka pitkän matkan se kulkee tänä aikana?

**Vastaus:** 25,0 m

**Tilanteet:**

- auto: Auto lähtee levosta ja kiihdyttää tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$ ajan ${{t}}\,\text{s}$.
- pyora: Pyöräilijä lähtee levosta ja kiihdyttää tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$ ajan ${{t}}\,\text{s}$.
- kelkka: Kelkka lähtee levosta mäestä ja kiihtyy tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$ ajan ${{t}}\,\text{s}$.

**Kysymys:** Kuinka pitkän matkan se kulkee tänä aikana?

**Ratkaisu:**

1. **Annettu ja kysytty.** Annettu: alkunopeus $v_0=0$, kiihtyvyys $a={{acc}}\,\text{m/s}^2$ ja aika $t={{t}}\,\text{s}$. Kysytty: matka $s$.
2. **Periaate.** Kappale lähtee levosta, joten alkunopeus on nolla. Matka on $(t, v)$-kuvaajan alle jäävä kolmion ala.
3. **Kaava.** $s=v_0t+\dfrac{1}{2}at^2=\dfrac{1}{2}at^2$
4. **Muunnokset.** Ei tarvita: arvot ovat jo yksiköissä $\text{m/s}^2$ ja $\text{s}$.
5. **Sijoitus.** $s=\dfrac{1}{2}\cdot {{acc}}\,\text{m/s}^2\cdot({{t}}\,\text{s})^2$
6. **Vastaus.** $s={{a}}\,\text{m}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Matka on puolet siitä, mitä kappale kulkisi koko ajan loppunopeudellaan $at$.

### Virhepalautteet

- `km-puoli`: Puolikas jäi pois. Kiihtyvän osan ala on kolmio, joten siitä otetaan puolet: $\dfrac{1}{2}at^2$.
- `km-nelio`: Aika jäi neliöimättä. Kiihtyvän osan termi on $\dfrac{1}{2}at^2$: nopeuden kasvu $at$ kertautuu vielä ajalla.
- `km-v0`: Alkunopeus puuttuu. Kappaleella on jo alussa nopeus, joten matkaan kuuluu myös suorakulmio $v_0t$.
- `kl-puoli`: Puolikas jäi pois. Levosta lähtevän matka on kolmion ala, joten siitä otetaan puolet: $\dfrac{1}{2}at^2$.
- `kl-nelio`: Aika jäi neliöimättä. Matka on $\dfrac{1}{2}at^2$, jossa aika on toisessa potenssissa.

## Kytketyt kappaleet (`fy4-r-kytketyt`)

### Variantti `kytketyt-a`

![Pöydällä on kärry, massa m1, ja siihen sidottu lanka kulkee väkipyörän yli riippuvaan punnukseen, massa m2. Vieressä ovat kärryn voimakuvio (tukivoima N, paino G1, jännitysvoima T1) ja punnuksen voimakuvio (jännitysvoima T2 ylös, paino G2 alas).](../../../assets/pics/fy4/rutiini-kytketyt.webp)

**Kuvan vaihtoehtoinen teksti:** Pöydällä on kärry, massa m1, ja siihen sidottu lanka kulkee väkipyörän yli riippuvaan punnukseen, massa m2. Vieressä ovat kärryn voimakuvio (tukivoima N, paino G1, jännitysvoima T1) ja punnuksen voimakuvio (jännitysvoima T2 ylös, paino G2 alas).

**Esimerkki:** Pöydällä olevaan kevyeen kärryyn (massa $m_1=$ $0{,}800\,\text{kg}$) on sidottu lanka. Lanka kulkee väkipyörän yli punnukseen, jonka massa on $m_2=$ $0{,}200\,\text{kg}$. Kitkaa ja ilmanvastusta ei ole, lanka on kevyt ja venymätön, väkipyörä on kevyt ja $g=9{,}81\,\text{m/s}^{2}$. Kuinka suuri on kärryn kiihtyvyys?

**Vastaus:** 1,96 m/s²

**Tilanteet:**

- pieni: Pöydällä olevaan kevyeen kärryyn (massa $m_1=$ ${{m1}}\,\text{kg}$) on sidottu lanka. Lanka kulkee väkipyörän yli punnukseen, jonka massa on $m_2=$ ${{m2}}\,\text{kg}$. Kitkaa ja ilmanvastusta ei ole, lanka on kevyt ja venymätön, väkipyörä on kevyt ja $g={{g}}\,\text{m/s}^{2}$.
- kuormattu: Kuormattu kärry, jonka massa on $m_1=$ ${{m1}}\,\text{kg}$, on pöydällä. Siitä lähtee lanka väkipyörän yli riippuvaan punnukseen, jonka massa on $m_2=$ ${{m2}}\,\text{kg}$. Kitkaa ja ilmanvastusta ei ole, lanka on kevyt ja venymätön, väkipyörä on kevyt ja $g={{g}}\,\text{m/s}^{2}$.
- mittaus: Fysiikan mittauksessa kärry (massa $m_1=$ ${{m1}}\,\text{kg}$) liikkuu pöydällä, kun riippuva punnus (massa $m_2=$ ${{m2}}\,\text{kg}$) vetää sitä väkipyörän yli kulkevalla langalla. Kitkaa ja ilmanvastusta ei ole, lanka on kevyt ja venymätön, väkipyörä on kevyt ja $g={{g}}\,\text{m/s}^{2}$.

**Kysymys:** Kuinka suuri on kärryn kiihtyvyys?

**Ratkaisu:**

1. **Annettu ja kysytty.** Annettu: $m_1={{m1}}\,\text{kg}$, $m_2={{m2}}\,\text{kg}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: kiihtyvyys $a$.
2. **Periaate.** Lanka ei veny, joten kappaleilla on sama kiihtyvyys $a$. Lanka ja väkipyörä ovat kevyitä, joten jännitysvoima $T$ on langan molemmissa päissä sama. Kummallekin kirjoitetaan Newtonin II lain mukainen liikeyhtälö $\Sigma F=ma$.
3. **Kaava.** Kärry ja punnus: $T=m_1a$ ja $m_2g-T=m_2a$. Laskemalla yhtälöt yhteen $T$ supistuu pois: $m_2g=(m_1+m_2)a$, joten $a=\dfrac{m_2g}{m_1+m_2}$.
4. **Muunnokset.** Ei tarvita: massat ovat kilogrammoina.
5. **Sijoitus.** $a=\dfrac{ {{m2}}\,\text{kg}\cdot{{g}}\,\text{m/s}^{2} }{ {{m1}}\,\text{kg}+{{m2}}\,\text{kg} }$
6. **Vastaus.** $a={{a}}\,\text{m/s}^{2}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Kiihtyvyys on pienempi kuin $g$, koska punnuksen paino kiihdyttää myös kärryä.

### Variantti `kytketyt-t`

![Pöydällä on kärry, massa m1, ja siihen sidottu lanka kulkee väkipyörän yli riippuvaan punnukseen, massa m2. Vieressä ovat kärryn voimakuvio (tukivoima N, paino G1, jännitysvoima T1) ja punnuksen voimakuvio (jännitysvoima T2 ylös, paino G2 alas).](../../../assets/pics/fy4/rutiini-kytketyt.webp)

**Kuvan vaihtoehtoinen teksti:** Pöydällä on kärry, massa m1, ja siihen sidottu lanka kulkee väkipyörän yli riippuvaan punnukseen, massa m2. Vieressä ovat kärryn voimakuvio (tukivoima N, paino G1, jännitysvoima T1) ja punnuksen voimakuvio (jännitysvoima T2 ylös, paino G2 alas).

**Esimerkki:** Pöydällä olevaan kevyeen kärryyn (massa $m_1=$ $0{,}800\,\text{kg}$) on sidottu lanka. Lanka kulkee väkipyörän yli punnukseen, jonka massa on $m_2=$ $0{,}200\,\text{kg}$. Kitkaa ja ilmanvastusta ei ole, lanka on kevyt ja venymätön, väkipyörä on kevyt ja $g=9{,}81\,\text{m/s}^{2}$. Kuinka suuri on langan jännitysvoima?

**Vastaus:** 1,57 N

**Tilanteet:**

- pieni: Pöydällä olevaan kevyeen kärryyn (massa $m_1=$ ${{m1}}\,\text{kg}$) on sidottu lanka. Lanka kulkee väkipyörän yli punnukseen, jonka massa on $m_2=$ ${{m2}}\,\text{kg}$. Kitkaa ja ilmanvastusta ei ole, lanka on kevyt ja venymätön, väkipyörä on kevyt ja $g={{g}}\,\text{m/s}^{2}$.
- kuormattu: Kuormattu kärry, jonka massa on $m_1=$ ${{m1}}\,\text{kg}$, on pöydällä. Siitä lähtee lanka väkipyörän yli riippuvaan punnukseen, jonka massa on $m_2=$ ${{m2}}\,\text{kg}$. Kitkaa ja ilmanvastusta ei ole, lanka on kevyt ja venymätön, väkipyörä on kevyt ja $g={{g}}\,\text{m/s}^{2}$.
- mittaus: Fysiikan mittauksessa kärry (massa $m_1=$ ${{m1}}\,\text{kg}$) liikkuu pöydällä, kun riippuva punnus (massa $m_2=$ ${{m2}}\,\text{kg}$) vetää sitä väkipyörän yli kulkevalla langalla. Kitkaa ja ilmanvastusta ei ole, lanka on kevyt ja venymätön, väkipyörä on kevyt ja $g={{g}}\,\text{m/s}^{2}$.

**Kysymys:** Kuinka suuri on langan jännitysvoima?

**Ratkaisu:**

1. **Annettu ja kysytty.** Annettu: $m_1={{m1}}\,\text{kg}$, $m_2={{m2}}\,\text{kg}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: langan jännitysvoima $T$.
2. **Periaate.** Lanka ei veny, joten kappaleilla on sama kiihtyvyys $a$. Lanka ja väkipyörä ovat kevyitä, joten jännitysvoima $T$ on langan molemmissa päissä sama. Kummallekin kirjoitetaan liikeyhtälö $\Sigma F=ma$.
3. **Kaava.** Kärry ja punnus: $T=m_1a$ ja $m_2g-T=m_2a$. Yhteenlaskettuina $a=\dfrac{m_2g}{m_1+m_2}$, ja kärryn yhtälöstä $T=m_1a=\dfrac{m_1m_2g}{m_1+m_2}$.
4. **Muunnokset.** Ei tarvita: massat ovat kilogrammoina.
5. **Sijoitus.** $T=\dfrac{ {{m1}}\cdot{{m2}}\cdot{{g}} }{ {{m1}}+{{m2}} }\,\dfrac{\text{kg}\cdot\text{m}}{\text{s}^{2}}$
6. **Vastaus.** $T={{a}}\,\text{N}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Jännitysvoima on pienempi kuin punnuksen paino $m_2g$, koska punnus kiihtyy alaspäin.

### Virhepalautteet

- `kytketyt-a-vain-karry`: Jaoit pelkällä kärryn massalla. Punnuksen paino kiihdyttää sekä kärryä että punnusta, joten jakajassa on yhteismassa $m_1+m_2$.
- `kytketyt-a-karryn-paino`: Käytit liikkeelle panevana voimana kärryn painoa. Kärryn paino ja pöydän tukivoima kumoavat toisensa; vain punnuksen paino $m_2g$ kiihdyttää kappaleita.
- `kytketyt-t-punnuksen-paino`: Jännitysvoima ei ole punnuksen paino. Punnus kiihtyy alaspäin, joten lanka kannattelee sitä painoa pienemmällä voimalla. Laske voima liikeyhtälöstä.
- `kytketyt-t-vaara-massa`: Kerroit kiihtyvyyden punnuksen massalla. Kärryn ainoa vaakasuora voima on jännitysvoima, joten kärryn liikeyhtälössä on kärryn massa: $T=m_1a$.

## Rekyyli (`fy4-r-rekyyli`)

### Variantti `rekyyli-v`

**Esimerkki:** Kaksi lepäävää vaunua työntyy puristetun jousen voimasta erilleen vaakasuoralla radalla. Vaunun 1 massa on $0{,}600\,\text{kg}$ ja vaunun 2 massa $0{,}400\,\text{kg}$. Vaunu 1 saa nopeuden $1{,}50\,\text{m/s}$. Kitkaa ei oteta huomioon. Kuinka suuren nopeuden vaunu 2 saa?

**Vastaus:** 2,25 m/s

**Tilanteet:**

- jousi: Kaksi lepäävää vaunua työntyy puristetun jousen voimasta erilleen vaakasuoralla radalla. Vaunun 1 massa on ${{m1}}\,\text{kg}$ ja vaunun 2 massa ${{m2}}\,\text{kg}$. Vaunu 1 saa nopeuden ${{v1}}\,\text{m/s}$. Kitkaa ei oteta huomioon.
- magneetit: Kahdessa pienessä vaunussa on toisiaan hylkivät magneetit. Vaunut pidetään vaakasuoralla radalla paikoillaan vastakkain ja päästetään irti. Vaunun 1 massa on ${{m1}}\,\text{kg}$, vaunun 2 massa ${{m2}}\,\text{kg}$, ja vaunu 1 saa nopeuden ${{v1}}\,\text{m/s}$. Kitkaa ei oteta huomioon.
- liukurit: Ilmatyynyradalla kaksi lepäävää liukuvaunua työntyy jousen avulla erilleen. Vaunun 1 massa on ${{m1}}\,\text{kg}$ ja vaunun 2 massa ${{m2}}\,\text{kg}$. Vaunu 1 saa nopeuden ${{v1}}\,\text{m/s}$. Kitkaa ei ole.

**Kysymys:** Kuinka suuren nopeuden vaunu 2 saa?

**Ratkaisu:**

1. **Annettu ja kysytty.** Annettu: $m_1={{m1}}\,\text{kg}$, $v_1={{v1}}\,\text{m/s}$, $m_2={{m2}}\,\text{kg}$. Kysytty: vaunun 2 nopeuden suuruus $v_2$.
2. **Periaate.** Ulkoisten voimien summa on vaakasuunnassa nolla, joten liikemäärä säilyy. Alussa vaunut ovat levossa ja kokonaisliikemäärä on nolla.
3. **Kaava.** Vaunun 1 suunta on positiivinen: $0=m_1v_1-m_2v_2$, joten $v_2=\dfrac{m_1v_1}{m_2}$.
4. **Muunnokset.** Ei tarvita: massat ovat kilogrammoina ja nopeus yksikössä $\text{m/s}$.
5. **Sijoitus.** $v_2=\dfrac{ {{m1}}\,\text{kg}\cdot{{v1}}\,\text{m/s} }{ {{m2}}\,\text{kg} }$
6. **Vastaus.** $v_2={{a}}\,\text{m/s}$, suunta on vastakkainen kuin vaunulla 1. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Liikemäärät ovat yhtä suuret, $m_2v_2=m_1v_1$: kevyempi vaunu saa suuremman nopeuden.

### Virhepalautteet

- `rekyyli-v-kaanteinen`: Massojen suhde on väärin päin. Liikemäärien suuruudet ovat yhtä suuret, $m_1v_1=m_2v_2$, joten raskaampi vaunu liikkuu hitaammin.
- `rekyyli-v-sama`: Annoit kummallekin vaunulle saman nopeuden. Massat ovat eri suuret, joten säilyy liikemäärä $mv$, ei nopeus.
- `rekyyli-v-yhteismassa`: Jaoit yhteismassalla. Vaunut eivät liiku yhdessä, vaan erkanevat: kummallakin on oma massansa ja oma nopeutensa, ja $m_1v_1=m_2v_2$.

## Kelluminen (`fy4-r-kelluminen`)

### Variantti `kelluminen-upos`

![Kappale kelluu vesiastiassa osittain upoksissa. Mittaviivat näyttävät koko kappaleen tilavuuden V ja upoksissa olevan osan tilavuuden Vsyrj. Vieressä on voimakuvio: noste ylöspäin ja paino alaspäin.](../../../assets/pics/fy4/rutiini-kelluminen.webp)

**Kuvan vaihtoehtoinen teksti:** Kappale kelluu vesiastiassa osittain upoksissa. Mittaviivat näyttävät koko kappaleen tilavuuden V ja upoksissa olevan osan tilavuuden Vsyrj. Vieressä on voimakuvio: noste ylöspäin ja paino alaspäin.

**Esimerkki:** Puupalikka kelluu vedessä (tiheys $1{,}00\cdot10^{3}\,\text{kg/m}^{3}$). Sen tilavuus on $2{,}40\,\text{dm}^{3}$ ja tiheys $650\,\text{kg/m}^{3}$. Kuinka suuri tilavuus kappaleesta on upoksissa?

**Vastaus:** 1,56 dm³

**Tilanteet:**

- puupalikka: Puupalikka kelluu vedessä (tiheys $1{,}00\cdot10^{3}\,\text{kg/m}^{3}$). Sen tilavuus on ${{V}}\,\text{dm}^{3}$ ja tiheys ${{r}}\,\text{kg/m}^{3}$.
- muovi: Muovikappale kelluu vedessä (tiheys $1{,}00\cdot10^{3}\,\text{kg/m}^{3}$). Sen tilavuus on ${{V}}\,\text{dm}^{3}$ ja tiheys ${{r}}\,\text{kg/m}^{3}$.
- polli: Puupölli kelluu vedessä (tiheys $1{,}00\cdot10^{3}\,\text{kg/m}^{3}$). Sen tilavuus on ${{V}}\,\text{dm}^{3}$ ja tiheys ${{r}}\,\text{kg/m}^{3}$.

**Kysymys:** Kuinka suuri tilavuus kappaleesta on upoksissa?

**Ratkaisu:**

1. **Annettu ja kysytty.** Annettu: $V={{V}}\,\text{dm}^{3}$, $\rho={{r}}\,\text{kg/m}^{3}$, $\rho_\text{vesi}=1{,}00\cdot10^{3}\,\text{kg/m}^{3}$. Kysytty: upoksissa oleva tilavuus $V_\text{syrj}$.
2. **Periaate.** Kelluva kappale on tasapainossa, $\Sigma\overline{F}=\overline{0}$: noste ja paino ovat yhtä suuret. Arkhimedeen lain mukaan noste on syrjäytetyn veden paino.
3. **Kaava.** $F_\text{noste}=G$, eli $\rho_\text{vesi}V_\text{syrj}g=\rho Vg$. Kun $g$ supistetaan, saadaan $V_\text{syrj}=\dfrac{\rho}{\rho_\text{vesi}}\,V$.
4. **Muunnokset.** Ei tarvita: tiheyksien yksiköt supistuvat keskenään, joten tilavuus saadaan yksikössä $\text{dm}^{3}$.
5. **Sijoitus.** $V_\text{syrj}=\dfrac{ {{r}}\,\text{kg/m}^{3} }{1{,}00\cdot10^{3}\,\text{kg/m}^{3}}\cdot{{V}}\,\text{dm}^{3}$
6. **Vastaus.** $V_\text{syrj}={{a}}\,\text{dm}^{3}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Kappaleen tiheys on veden tiheyttä pienempi, joten upoksissa oleva tilavuus $V_\text{syrj}$ on pienempi kuin koko tilavuus $V$.

### Variantti `kelluminen-koko`

![Kappale kelluu vesiastiassa osittain upoksissa. Mittaviivat näyttävät koko kappaleen tilavuuden V ja upoksissa olevan osan tilavuuden Vsyrj. Vieressä on voimakuvio: noste ylöspäin ja paino alaspäin.](../../../assets/pics/fy4/rutiini-kelluminen.webp)

**Kuvan vaihtoehtoinen teksti:** Kappale kelluu vesiastiassa osittain upoksissa. Mittaviivat näyttävät koko kappaleen tilavuuden V ja upoksissa olevan osan tilavuuden Vsyrj. Vieressä on voimakuvio: noste ylöspäin ja paino alaspäin.

**Esimerkki:** Puupalikka kelluu vedessä (tiheys $1{,}00\cdot10^{3}\,\text{kg/m}^{3}$). Sen tiheys on $650\,\text{kg/m}^{3}$, ja pinnan alla olevan osan tilavuus on $1{,}56\,\text{dm}^{3}$. Mikä on koko kappaleen tilavuus?

**Vastaus:** 2,40 dm³

**Tilanteet:**

- puupalikka: Puupalikka kelluu vedessä (tiheys $1{,}00\cdot10^{3}\,\text{kg/m}^{3}$). Sen tiheys on ${{r}}\,\text{kg/m}^{3}$, ja pinnan alla olevan osan tilavuus on ${{vu}}\,\text{dm}^{3}$.
- muovi: Muovikappale kelluu vedessä (tiheys $1{,}00\cdot10^{3}\,\text{kg/m}^{3}$). Sen tiheys on ${{r}}\,\text{kg/m}^{3}$, ja pinnan alla olevan osan tilavuus on ${{vu}}\,\text{dm}^{3}$.
- polli: Puupölli kelluu vedessä (tiheys $1{,}00\cdot10^{3}\,\text{kg/m}^{3}$). Sen tiheys on ${{r}}\,\text{kg/m}^{3}$, ja pinnan alla olevan osan tilavuus on ${{vu}}\,\text{dm}^{3}$.

**Kysymys:** Mikä on koko kappaleen tilavuus?

**Ratkaisu:**

1. **Annettu ja kysytty.** Annettu: $V_\text{syrj}={{vu}}\,\text{dm}^{3}$, $\rho={{r}}\,\text{kg/m}^{3}$, $\rho_\text{vesi}=1{,}00\cdot10^{3}\,\text{kg/m}^{3}$. Kysytty: koko tilavuus $V$.
2. **Periaate.** Kelluva kappale on tasapainossa, $\Sigma\overline{F}=\overline{0}$: noste ja paino ovat yhtä suuret. Arkhimedeen lain mukaan noste on syrjäytetyn veden paino.
3. **Kaava.** $F_\text{noste}=G$, eli $\rho_\text{vesi}V_\text{syrj}g=\rho Vg$. Kun $g$ supistetaan, saadaan $V=\dfrac{\rho_\text{vesi}}{\rho}\,V_\text{syrj}$.
4. **Muunnokset.** Ei tarvita: tiheyksien yksiköt supistuvat keskenään, joten tilavuus saadaan yksikössä $\text{dm}^{3}$.
5. **Sijoitus.** $V=\dfrac{1{,}00\cdot10^{3}\,\text{kg/m}^{3}}{ {{r}}\,\text{kg/m}^{3} }\cdot{{vu}}\,\text{dm}^{3}$
6. **Vastaus.** $V={{a}}\,\text{dm}^{3}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Kappaleen tiheys on veden tiheyttä pienempi, joten upoksissa oleva tilavuus $V_\text{syrj}$ on pienempi kuin koko tilavuus $V$.

### Virhepalautteet

- `kelluminen-upos-pinnan-yla`: Laskit pinnan yläpuolelle jäävän osan. Upoksissa olevan osan osuus tilavuudesta on $\rho/\rho_\text{vesi}$.
- `kelluminen-upos-kaanteinen`: Tiheyksien suhde on väärin päin: upoksissa ei voi olla enempää kuin koko kappale. Osuus on $\rho/\rho_\text{vesi}$.
- `kelluminen-koko-kaanteinen`: Tiheyksien suhde on väärin päin. Koko kappale on suurempi kuin upoksissa oleva osa, joten upoksissa oleva tilavuus jaetaan osuudella $\rho/\rho_\text{vesi}$.
- `kelluminen-koko-pinnan-yla`: Käytit pinnan yläpuolisen osan osuutta $1-\rho/\rho_\text{vesi}$. Upoksissa olevan osan osuus on $\rho/\rho_\text{vesi}$.

## Mekaanisen energian häviö (`fy4-r-energiahavio`)

### Variantti `havio-j`

![Energiapylväät ilman lukuja: alussa vain potentiaalienergian pylväs, sitten vastusten tekemä negatiivinen työ W ja lopussa vain liike-energian pylväs, joka on alun pylvästä matalampi työn W verran.](../../../assets/pics/fy4/rutiini-energiahavio.webp)

**Kuvan vaihtoehtoinen teksti:** Energiapylväät ilman lukuja: alussa vain potentiaalienergian pylväs, sitten vastusten tekemä negatiivinen työ W ja lopussa vain liike-energian pylväs, joka on alun pylvästä matalampi työn W verran.

**Esimerkki:** Lapsen massa on $27{,}0\,\text{kg}$. Hän lähtee levosta liukumäen huipulta ja liukuu pystysuunnassa $2{,}00\,\text{m}$ alaspäin. Alhaalla hänen nopeutensa on $4{,}00\,\text{m/s}$. Käytä arvoa $g=9{,}81\,\text{m/s}^2$. Kuinka paljon mekaanista energiaa muuttuu laskun aikana muiksi energiamuodoiksi? Anna vastaus yksikössä $\text{J}$.

**Vastaus:** 314 J

**Tilanteet:**

- liukumaki: Lapsen massa on ${{m}}\,\text{kg}$. Hän lähtee levosta liukumäen huipulta ja liukuu pystysuunnassa ${{h}}\,\text{m}$ alaspäin. Alhaalla hänen nopeutensa on ${{v}}\,\text{m/s}$. Käytä arvoa $g={{g}}\,\text{m/s}^2$.
- kelkka: Kelkkailijan ja kelkan yhteismassa on ${{m}}\,\text{kg}$. He lähtevät levosta ja laskevat rinnettä, jonka korkeusero on ${{h}}\,\text{m}$. Alhaalla nopeus on ${{v}}\,\text{m/s}$. Käytä arvoa $g={{g}}\,\text{m/s}^2$.
- rullalauta: Rullalautailijan ja laudan yhteismassa on ${{m}}\,\text{kg}$. Hän lähtee levosta rampin yläreunalta ja rullaa pystysuunnassa ${{h}}\,\text{m}$ alaspäin. Alhaalla hänen nopeutensa on ${{v}}\,\text{m/s}$. Käytä arvoa $g={{g}}\,\text{m/s}^2$.

**Kysymys:** Kuinka paljon mekaanista energiaa muuttuu laskun aikana muiksi energiamuodoiksi? Anna vastaus yksikössä $\text{J}$.

**Ratkaisu:**

1. **Annettu ja kysytty.** Annettu: $m={{m}}\,\text{kg}$, $h={{h}}\,\text{m}$, $v={{v}}\,\text{m/s}$, $g={{g}}\,\text{m/s}^2$, alkunopeus nolla. Kysytty: mekaanisen energian häviö $|W|$ yksikössä $\text{J}$.
2. **Periaate.** Valitaan nollataso alas. Alussa on vain potentiaalienergiaa ja lopussa vain liike-energiaa. Liikettä vastustavat voimat tekevät negatiivisen työn $W$, joten mekaaninen energia pienenee määrän $|W|$: se muuttuu sisäenergiaksi, joka siirtyy lämpönä ympäristöön.
3. **Kaava.** $mgh+W=\tfrac12mv^2$, joten $|W|=mgh-\tfrac12mv^2$
4. **Muunnokset.** Ei tarvita: kaikki arvot ovat SI-yksiköissä.
5. **Sijoitus.** $E_\text{p}={{m}}\,\text{kg}\cdot{{g}}\,\text{m/s}^2\cdot{{h}}\,\text{m}$ ja $E_\text{k}=\tfrac12\cdot{{m}}\,\text{kg}\cdot({{v}}\,\text{m/s})^2$, joten $|W|=E_\text{p}-E_\text{k}$.
6. **Vastaus.** $|W|={{a}}\,\text{J}$. Massassa, korkeudessa ja nopeudessa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Häviö ja liike-energia ovat yhteensä alun potentiaalienergia: ${{a}}\,\text{J}+\tfrac12\cdot{{m}}\,\text{kg}\cdot({{v}}\,\text{m/s})^2\approx{{m}}\,\text{kg}\cdot{{g}}\,\text{m/s}^2\cdot{{h}}\,\text{m}$.

### Variantti `havio-kj`

![Energiapylväät ilman lukuja: alussa vain potentiaalienergian pylväs, sitten vastusten tekemä negatiivinen työ W ja lopussa vain liike-energian pylväs, joka on alun pylvästä matalampi työn W verran.](../../../assets/pics/fy4/rutiini-energiahavio.webp)

**Kuvan vaihtoehtoinen teksti:** Energiapylväät ilman lukuja: alussa vain potentiaalienergian pylväs, sitten vastusten tekemä negatiivinen työ W ja lopussa vain liike-energian pylväs, joka on alun pylvästä matalampi työn W verran.

**Esimerkki:** Laskettelijan massa varusteineen on $55{,}0\,\text{kg}$. Hän lähtee levosta ja laskee rinnettä, jonka korkeusero on $4{,}00\,\text{m}$. Alhaalla hänen nopeutensa on $7{,}00\,\text{m/s}$. Käytä arvoa $g=9{,}81\,\text{m/s}^2$. Kuinka paljon mekaanista energiaa muuttuu laskun aikana muiksi energiamuodoiksi? Anna vastaus yksikössä $\text{kJ}$.

**Vastaus:** 0,811 kJ

**Tilanteet:**

- laskija: Laskettelijan massa varusteineen on ${{m}}\,\text{kg}$. Hän lähtee levosta ja laskee rinnettä, jonka korkeusero on ${{h}}\,\text{m}$. Alhaalla hänen nopeutensa on ${{v}}\,\text{m/s}$. Käytä arvoa $g={{g}}\,\text{m/s}^2$.
- pulkka: Pulkan ja laskijan yhteismassa on ${{m}}\,\text{kg}$. He lähtevät levosta ja laskevat lumista mäkeä, jonka korkeusero on ${{h}}\,\text{m}$. Alhaalla nopeus on ${{v}}\,\text{m/s}$. Käytä arvoa $g={{g}}\,\text{m/s}^2$.
- pyora: Pyöräilijän ja pyörän yhteismassa on ${{m}}\,\text{kg}$. Hän lähtee levosta ja rullaa alamäkeä polkematta. Korkeusero on ${{h}}\,\text{m}$ ja nopeus alhaalla ${{v}}\,\text{m/s}$. Käytä arvoa $g={{g}}\,\text{m/s}^2$.

**Kysymys:** Kuinka paljon mekaanista energiaa muuttuu laskun aikana muiksi energiamuodoiksi? Anna vastaus yksikössä $\text{kJ}$.

**Ratkaisu:**

1. **Annettu ja kysytty.** Annettu: $m={{m}}\,\text{kg}$, $h={{h}}\,\text{m}$, $v={{v}}\,\text{m/s}$, $g={{g}}\,\text{m/s}^2$, alkunopeus nolla. Kysytty: mekaanisen energian häviö $|W|$ yksikössä $\text{kJ}$.
2. **Periaate.** Valitaan nollataso alas. Alussa on vain potentiaalienergiaa ja lopussa vain liike-energiaa. Liikettä vastustavat voimat tekevät negatiivisen työn $W$, joten mekaaninen energia pienenee määrän $|W|$: se muuttuu sisäenergiaksi, joka siirtyy lämpönä ympäristöön.
3. **Kaava.** $mgh+W=\tfrac12mv^2$, joten $|W|=mgh-\tfrac12mv^2$
4. **Muunnokset.** Tulos muunnetaan kilojouleiksi: $1\,\text{kJ}=1000\,\text{J}$.
5. **Sijoitus.** $E_\text{p}={{m}}\,\text{kg}\cdot{{g}}\,\text{m/s}^2\cdot{{h}}\,\text{m}$ ja $E_\text{k}=\tfrac12\cdot{{m}}\,\text{kg}\cdot({{v}}\,\text{m/s})^2$, joten $|W|=E_\text{p}-E_\text{k}$.
6. **Vastaus.** $|W|={{a}}\,\text{kJ}$. Massassa, korkeudessa ja nopeudessa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Häviö ja liike-energia ovat yhteensä alun potentiaalienergia: ${{a}}\cdot1000\,\text{J}+\tfrac12\cdot{{m}}\,\text{kg}\cdot({{v}}\,\text{m/s})^2\approx{{m}}\,\text{kg}\cdot{{g}}\,\text{m/s}^2\cdot{{h}}\,\text{m}$.

### Virhepalautteet

- `havio-j-potentiaali`: Tämä on alun potentiaalienergia. Osa siitä on alhaalla yhä jäljellä liike-energiana: häviö on alun potentiaalienergia vähennettynä lopun liike-energialla.
- `havio-j-liike`: Tämä on lopun liike-energia. Kysytty on matkalla hävinnyt energia: vertaa liike-energiaa alun potentiaalienergiaan $mgh$.
- `havio-j-summa`: Energiat on laskettu yhteen. Häviö on erotus: mekaaninen energia alussa vähennettynä mekaanisella energialla lopussa.
- `havio-j-ei-nelio`: Nopeutta ei ole korotettu toiseen potenssiin. Liike-energia on $E_\text{k}=\tfrac12mv^2$.
- `havio-kj-potentiaali`: Tämä on alun potentiaalienergia. Osa siitä on alhaalla yhä jäljellä liike-energiana: häviö on alun potentiaalienergia vähennettynä lopun liike-energialla.
- `havio-kj-liike`: Tämä on lopun liike-energia. Kysytty on matkalla hävinnyt energia: vertaa liike-energiaa alun potentiaalienergiaan $mgh$.
- `havio-kj-summa`: Energiat on laskettu yhteen. Häviö on erotus: mekaaninen energia alussa vähennettynä mekaanisella energialla lopussa.
- `havio-kj-ei-nelio`: Nopeutta ei ole korotettu toiseen potenssiin. Liike-energia on $E_\text{k}=\tfrac12mv^2$.
- `havio-kj-ei-kj`: Tulos on joulina. Kun vastaus halutaan kilojouleina, jaa tuhannella: $1\,\text{kJ}=1000\,\text{J}$.

## Impulssi ja keskimääräinen voima (`fy4-r-impulssi`)

### Variantti `voima`

![Pallo ennen seinään osumista ja sen jälkeen: ensin se liikkuu kohti seinää ja sitten poispäin. Törmäyksen jälkeistä liikemäärää kuvaava nuoli p on lyhyempi kuin nuoli p₀.](../../../assets/pics/fy4/rutiini-impulssi.webp)

**Kuvan vaihtoehtoinen teksti:** Pallo ennen seinään osumista ja sen jälkeen: ensin se liikkuu kohti seinää ja sitten poispäin. Törmäyksen jälkeistä liikemäärää kuvaava nuoli p on lyhyempi kuin nuoli p₀.

**Esimerkki:** Jalkapallo, jonka massa on $0{,}430\,\text{kg}$, osuu seinään vaakasuunnassa nopeudella $12{,}0\,\text{m/s}$ ja kimpoaa suoraan takaisin nopeudella $8{,}00\,\text{m/s}$. Kosketus kestää $0{,}0150\,\text{s}$. Kuinka suuren keskimääräisen voiman seinä kohdistaa palloon? Anna vastaus yksikössä $\text{N}$.

**Vastaus:** 573 N

**Tilanteet:**

- jalkapallo: Jalkapallo, jonka massa on ${{m}}\,\text{kg}$, osuu seinään vaakasuunnassa nopeudella ${{v1}}\,\text{m/s}$ ja kimpoaa suoraan takaisin nopeudella ${{v2}}\,\text{m/s}$. Kosketus kestää ${{dt}}\,\text{s}$.
- kasipallo: Pelaaja heittää seinään käsipallon, jonka massa on ${{m}}\,\text{kg}$. Pallo osuu seinään vaakasuunnassa nopeudella ${{v1}}\,\text{m/s}$ ja palaa vastakkaiseen suuntaan nopeudella ${{v2}}\,\text{m/s}$. Kosketusaika on ${{dt}}\,\text{s}$.
- koripallo: Koripallo, jonka massa on ${{m}}\,\text{kg}$, syötetään vaakasuunnassa seinään nopeudella ${{v1}}\,\text{m/s}$. Se kimpoaa suoraan takaisin nopeudella ${{v2}}\,\text{m/s}$ ja koskettaa seinää ${{dt}}\,\text{s}$.
- kumipallo: Kumipallo, jonka massa on ${{m}}\,\text{kg}$, osuu seinään vaakasuunnassa nopeudella ${{v1}}\,\text{m/s}$ ja kimpoaa takaisin nopeudella ${{v2}}\,\text{m/s}$. Törmäys kestää ${{dt}}\,\text{s}$.

**Kysymys:** Kuinka suuren keskimääräisen voiman seinä kohdistaa palloon? Anna vastaus yksikössä $\text{N}$.

**Ratkaisu:**

1. **Annettu ja kysytty.** Annettu: $m={{m}}\,\text{kg}$, nopeus seinää kohti $v_1={{v1}}\,\text{m/s}$, nopeus seinästä poispäin $v_2={{v2}}\,\text{m/s}$, $\Delta t={{dt}}\,\text{s}$. Kysytty: keskimääräinen voima $F$.
2. **Periaate.** Impulssiperiaatteen mukaan seinän voiman impulssi on yhtä suuri kuin pallon liikemäärän muutos. Valitaan positiiviseksi suunta seinästä poispäin, jolloin nopeus muuttuu arvosta $-v_1$ arvoon $+v_2$.
3. **Kaava.** $F\Delta t=mv_2-(-mv_1)$, joten $F=\dfrac{m(v_1+v_2)}{\Delta t}$
4. **Muunnokset.** Ei tarvita: kaikki arvot ovat SI-yksiköissä.
5. **Sijoitus.** $F=\dfrac{ {{m}}\,\text{kg}\cdot({{v1}}+{{v2}})\,\text{m/s} }{ {{dt}}\,\text{s} }$
6. **Vastaus.** $F={{a}}\,\text{N}$, suunta seinästä poispäin. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Impulssi vastaa liikemäärän muutosta: ${{a}}\,\text{N}\cdot{{dt}}\,\text{s}\approx{{m}}\,\text{kg}\cdot({{v1}}+{{v2}})\,\text{m/s}$.

### Virhepalautteet

- `vahennetty`: Nopeudet on vähennetty toisistaan. Liikkeen suunta vaihtuu, joten nopeuksilla on vastakkaiset etumerkit ja liikemäärän muutoksen suuruus on $m(v_1+v_2)$.
- `vain-tulonopeus`: Kimpoaminen puuttuu. Pallo ei vain pysähdy: seinän täytyy antaa sille myös liikemäärä $mv_2$ poispäin seinästä.
- `ei-aikaa`: Tämä on liikemäärän muutos (impulssi), ei voima. Keskimääräinen voima on $F=\Delta p/\Delta t$.

## Pysähtymismatka (`fy4-r-pysahtymismatka`)

### Variantti `matka`

![(t, v)-kuvaaja ilman lukuja: nopeus pysyy vakiona reaktioajan ja pienenee sitten tasaisesti nollaan. Kuvaajan alla oleva pinta-ala on jaettu reaktiomatkaan ja jarrutusmatkaan.](../../../assets/pics/fy4/rutiini-pysahtyminen.webp)

**Kuvan vaihtoehtoinen teksti:** (t, v)-kuvaaja ilman lukuja: nopeus pysyy vakiona reaktioajan ja pienenee sitten tasaisesti nollaan. Kuvaajan alla oleva pinta-ala on jaettu reaktiomatkaan ja jarrutusmatkaan.

**Esimerkki:** Auto ajaa nopeudella $80{,}0\,\text{km/h}$, kun kuljettaja huomaa esteen. Reaktioaika on $1{,}00\,\text{s}$, ja sen jälkeen auto jarruttaa tasaisella hidastuvuudella $7{,}00\,\text{m/s}^2$. Kuinka pitkä on pysähtymismatka? Anna vastaus yksikössä $\text{m}$.

**Vastaus:** 57,5 m

**Tilanteet:**

- auto: Auto ajaa nopeudella ${{v}}\,\text{km/h}$, kun kuljettaja huomaa esteen. Reaktioaika on ${{tr}}\,\text{s}$, ja sen jälkeen auto jarruttaa tasaisella hidastuvuudella ${{d}}\,\text{m/s}^2$.
- mopo: Mopo kulkee nopeudella ${{v}}\,\text{km/h}$. Tielle vierii pallo, ja kuljettaja reagoi ${{tr}}\,\text{s}$ kuluttua. Hidastuvuus jarrutuksen aikana on ${{d}}\,\text{m/s}^2$.
- moottoripyora: Moottoripyöräilijä ajaa nopeudella ${{v}}\,\text{km/h}$ ja huomaa tiellä hirven. Reaktioaika on ${{tr}}\,\text{s}$ ja jarrutuksen hidastuvuus ${{d}}\,\text{m/s}^2$.
- linja-auto: Linja-auto ajaa nopeudella ${{v}}\,\text{km/h}$, kun edessä oleva liikenne pysähtyy. Kuljettajan reaktioaika on ${{tr}}\,\text{s}$, ja sen jälkeen auton hidastuvuus on ${{d}}\,\text{m/s}^2$.

**Kysymys:** Kuinka pitkä on pysähtymismatka? Anna vastaus yksikössä $\text{m}$.

**Ratkaisu:**

1. **Annettu ja kysytty.** Annettu: alkunopeus $v_0={{v}}\,\text{km/h}$, reaktioaika $t_\text{r}={{tr}}\,\text{s}$, hidastuvuus $a={{d}}\,\text{m/s}^2$. Kysytty: pysähtymismatka $s$.
2. **Periaate.** Reaktioajan ajan nopeus on vakio, ja jarrutuksessa se pienenee tasaisesti nollaan. Pysähtymismatka on reaktiomatkan ja jarrutusmatkan summa ($(t,v)$-kuvaajan kaksi pinta-alaa).
3. **Kaava.** $s=s_\text{r}+s_\text{j}=v_0t_\text{r}+\dfrac{v_0^2}{2a}$
4. **Muunnokset.** Nopeus on yksikössä $\text{km/h}$: $v_0=\dfrac{ {{v}} }{3{,}6}\,\text{m/s}$.
5. **Sijoitus.** $s=\dfrac{ {{v}} }{3{,}6}\,\text{m/s}\cdot{{tr}}\,\text{s}+\dfrac{\left(\dfrac{ {{v}} }{3{,}6}\,\text{m/s}\right)^2}{2\cdot{{d}}\,\text{m/s}^2}$
6. **Vastaus.** $s={{a}}\,\text{m}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Jarrutuksen osuus sopii tasaisesti hidastuvaan liikkeeseen: $2a\left(s-v_0t_\text{r}\right)\approx v_0^2$. Pysähtymismatka on myös pidempi kuin pelkkä reaktiomatka $v_0t_\text{r}$.

### Virhepalautteet

- `ei-muunnosta`: Nopeus on vielä yksikössä $\text{km/h}$. Muunna se ensin: $1\,\text{km/h}=\dfrac{1}{3{,}6}\,\text{m/s}$.
- `vain-jarrutus`: Reaktiomatka puuttuu. Ennen kuin jarrutus alkaa, ajoneuvo kulkee alkunopeudellaan matkan $v_0t_\text{r}$.
- `vain-reaktio`: Jarrutusmatka puuttuu. Reaktioajan jälkeen ajoneuvo kulkee vielä hidastuessaan matkan $\dfrac{v_0^2}{2a}$.
- `ei-puolta`: Jarrutusmatkasta puuttuu kerroin 2 nimittäjästä. Matka on $\dfrac{v_0^2}{2a}$, koska keskinopeus jarrutuksessa on $\dfrac{v_0}{2}$.
