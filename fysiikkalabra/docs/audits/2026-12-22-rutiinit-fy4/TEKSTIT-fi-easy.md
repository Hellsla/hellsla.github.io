# FY4:n rutiinipohjat: kaikki tekstit (selkosuomi)

## Nopeus (t, x)-kuvaajasta (`fy4-r-kuvaajanopeus`)

### Variantti `paikka`

![(t, x)-kuvaaja, jossa on kaksi suoraa viivaa. Kärry A on hetkellä 0 s paikassa 0 m ja hetkellä 10 s paikassa 60 m. Kärry B on hetkellä 0 s paikassa 40 m ja hetkellä 10 s paikassa 20 m.](../../../assets/pics/fy4/rutiini-nopeuskuvaaja.webp)

**Kuvan vaihtoehtoinen teksti:** (t, x)-kuvaaja, jossa on kaksi suoraa viivaa. Kärry A on hetkellä 0 s paikassa 0 m ja hetkellä 10 s paikassa 60 m. Kärry B on hetkellä 0 s paikassa 40 m ja hetkellä 10 s paikassa 20 m.

**Esimerkki:** Kuvassa on kahden kärryn $(t, x)$-kuvaaja. Se näyttää paikan $x$ eri hetkillä $t$. Kärry A jatkaa samalla nopeudella myös kuvan jälkeen. Missä kärry A on hetkellä $t=15{,}0\,\text{s}$?

**Vastaus:** 90,0 m

**Tilanteet:**

- *: Kuvassa on kahden kärryn $(t, x)$-kuvaaja. Se näyttää paikan $x$ eri hetkillä $t$. Kärry A jatkaa samalla nopeudella myös kuvan jälkeen.

**Kysymys:** Missä kärry A on hetkellä $t={{t}}\,\text{s}$?

**Ratkaisu:**

1. **Annettu ja kysytty.** Annettu: kuvaaja ja hetki $t={{t}}\,\text{s}$. Kysytty: kärryn A paikka $x$ tällä hetkellä.
2. **Periaate.** Kärryn A kuvaaja on suora, joten kärry liikkuu tasaisesti eli nopeus pysyy samana. Suoran kulmakerroin (jyrkkyys) on nopeus. Kärry lähtee origosta eli paikasta 0 m.
3. **Kaava.** $v=\dfrac{\Delta x}{\Delta t}$ ja $x=vt$.
4. **Muunnokset.** Ei tarvita. Lue kuvaajalta pisteet $(0\,\text{s};\,0\,\text{m})$ ja $(10\,\text{s};\,60\,\text{m})$. Siksi $v=\dfrac{60\,\text{m}}{10\,\text{s}}=6{,}0\,\text{m/s}$.
5. **Laskeminen.** $x=vt=6{,}0\,\text{m/s}\cdot {{t}}\,\text{s}$
6. **Vastaus.** $x={{a}}\,\text{m}$. Kuvaajan lukemat ovat tässä tarkkoja, joten vastauksessa on yhtä monta merkitsevää numeroa (tarkkuutta kertovaa numeroa) kuin hetkessä, {{sn}}.
7. **Onko järkevä?** Kärry on hetkellä $10\,\text{s}$ paikassa $60\,\text{m}$. Myöhemmin se on kauempana origosta. Siksi tulos on suurempi.

### Variantti `hetki`

![(t, x)-kuvaaja, jossa on kaksi suoraa viivaa. Kärry A on hetkellä 0 s paikassa 0 m ja hetkellä 10 s paikassa 60 m. Kärry B on hetkellä 0 s paikassa 40 m ja hetkellä 10 s paikassa 20 m.](../../../assets/pics/fy4/rutiini-nopeuskuvaaja.webp)

**Kuvan vaihtoehtoinen teksti:** (t, x)-kuvaaja, jossa on kaksi suoraa viivaa. Kärry A on hetkellä 0 s paikassa 0 m ja hetkellä 10 s paikassa 60 m. Kärry B on hetkellä 0 s paikassa 40 m ja hetkellä 10 s paikassa 20 m.

**Esimerkki:** Kuvassa on kahden kärryn $(t, x)$-kuvaaja. Se näyttää paikan $x$ eri hetkillä $t$. Kärry B jatkaa samalla nopeudella myös kuvan jälkeen. Millä hetkellä kärry B on paikassa $x=10{,}0\,\text{m}$?

**Vastaus:** 15,0 s

**Tilanteet:**

- *: Kuvassa on kahden kärryn $(t, x)$-kuvaaja. Se näyttää paikan $x$ eri hetkillä $t$. Kärry B jatkaa samalla nopeudella myös kuvan jälkeen.

**Kysymys:** Millä hetkellä kärry B on paikassa $x={{x}}\,\text{m}$?

**Ratkaisu:**

1. **Annettu ja kysytty.** Annettu: kuvaaja ja paikka $x={{x}}\,\text{m}$. Kysytty: hetki $t$, jolloin kärry B on tässä paikassa.
2. **Periaate.** Kärryn B kuvaaja on suora, joten kärry liikkuu tasaisesti eli nopeus pysyy samana. Se lähtee paikasta $x_0$ ja kulkee kohti origoa, joten paikka pienenee.
3. **Kaava.** $x=x_0-vt$. Ratkaise aika: $t=\dfrac{x_0-x}{v}$.
4. **Muunnokset.** Ei tarvita. Lue kuvaajalta $x_0=40\,\text{m}$ ja piste $(10\,\text{s};\,20\,\text{m})$. B:n nopeuden suuruus on $v=\dfrac{40\,\text{m}-20\,\text{m}}{10\,\text{s}}=2{,}0\,\text{m/s}$.
5. **Laskeminen.** $t=\dfrac{40\,\text{m}-{{x}}\,\text{m}}{2{,}0\,\text{m/s}}$
6. **Vastaus.** $t={{a}}\,\text{s}$. Kuvaajan lukemat ovat tässä tarkkoja, joten vastauksessa on {{sn}} merkitsevää numeroa (tarkkuutta kertovaa numeroa) kuten annetussa paikassa.
7. **Onko järkevä?** Kärry on hetkellä $10\,\text{s}$ paikassa $20\,\text{m}$. Kysytty paikka on lähempänä origoa. Siksi hetki on myöhäisempi kuin $10\,\text{s}$.

### Virhepalautteet

- `kv-ruutu`: Luit nopeudeksi yhden ruudun korkeuden. Nopeus on suoran kulmakerroin $v=\Delta x/\Delta t$. Lue kaksi pistettä ja jaa paikan muutos ajan muutoksella.
- `kv-loppupiste`: Tämä on kärryn paikka kuvan viimeisellä hetkellä. Kärry jatkaa samalla tavalla, joten jatka suoraa kysyttyyn hetkeen.
- `kv-alkupaikka`: Jaoit paikan nopeudella. Se toimii vain, kun kappale lähtee origosta. Kärry B lähtee paikasta $x_0$. Ota se huomioon yhtälössä $x=x_0-vt$.
- `kv-ruutunopeus`: Luit nopeudeksi yhden ruudun korkeuden. Laske nopeus suoran kulmakertoimesta: paikan muutos kahden pisteen välillä jaettuna ajan muutoksella.
- `kv-merkki`: Laskit lähtöpaikan ja paikan yhteen. Kärry B kulkee kohti origoa, joten paikka pienenee. Kuljettu matka on lähtöpaikan ja nykyisen paikan erotus.

## Kahden kappaleen kohtaaminen (`fy4-r-kohtaaminen`)

### Variantti `kohti`

**Esimerkki:** Suoralla juoksuradalla kaksi juoksijaa on $120\,\text{m}$ päässä toisistaan. He lähtevät samaan aikaan ja juoksevat toisiaan kohti. Heidän nopeutensa ovat $5{,}00\,\text{m/s}$ ja $3{,}00\,\text{m/s}$. Kuinka kauan kestää, että he kohtaavat eli ovat samassa paikassa?

**Vastaus:** 15,0 s

**Tilanteet:**

- juoksijat: Suoralla juoksuradalla kaksi juoksijaa on ${{d}}\,\text{m}$ päässä toisistaan. He lähtevät samaan aikaan ja juoksevat toisiaan kohti. Heidän nopeutensa ovat ${{v1}}\,\text{m/s}$ ja ${{v2}}\,\text{m/s}$.
- pyorailijat: Suoralla pyörätiellä kaksi pyöräilijää on ${{d}}\,\text{m}$ päässä toisistaan. He lähtevät samaan aikaan ja polkevat toisiaan kohti. Heidän nopeutensa ovat ${{v1}}\,\text{m/s}$ ja ${{v2}}\,\text{m/s}$.
- veneet: Tyynellä järvellä kaksi kilpasoutuvenettä (nopeaa soutuvenettä) on ${{d}}\,\text{m}$ päässä toisistaan. Ne lähtevät samaan aikaan ja soutavat toisiaan kohti. Niiden nopeudet ovat ${{v1}}\,\text{m/s}$ ja ${{v2}}\,\text{m/s}$.

**Kysymys:** Kuinka kauan kestää, että he kohtaavat eli ovat samassa paikassa?

**Ratkaisu:**

1. **Annettu ja kysytty.** Annettu: välimatka $d={{d}}\,\text{m}$ sekä nopeudet $v_1={{v1}}\,\text{m/s}$ ja $v_2={{v2}}\,\text{m/s}$. Kysytty: aika $t$.
2. **Periaate.** Kohtaaminen tarkoittaa, että molemmat ovat samassa paikassa samalla hetkellä. Valitaan origo eli nollakohta ensimmäisen lähtöpaikkaan. Positiivinen suunta on toista kohti.
3. **Kaava.** $x_1=v_1t$ ja $x_2=d-v_2t$. Kohtaamisessa $x_1=x_2$, joten $v_1t=d-v_2t$. Ratkaise aika: $t=\dfrac{d}{v_1+v_2}$.
4. **Muunnokset.** Ei tarvita: yksiköt ovat $\text{m}$ ja $\text{m/s}$.
5. **Laskeminen.** $t=\dfrac{{{d}}\,\text{m}}{{{v1}}\,\text{m/s}+{{v2}}\,\text{m/s}}$
6. **Vastaus.** $t={{a}}\,\text{s}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovaa numeroa), joten vastauksessa on {{sn}}.
7. **Onko järkevä?** Kun liikutaan toisiaan kohti, välimatka lyhenee joka sekunti nopeuksien summan verran. Siksi aika on lyhyempi kuin jos vain toinen liikkuisi.

### Variantti `saavutus`

**Esimerkki:** Suoralla juoksuradalla nopeampi juoksija on $120\,\text{m}$ hitaamman takana. Molemmat juoksevat samaan suuntaan. Nopeamman nopeus on $5{,}00\,\text{m/s}$ ja hitaamman $3{,}00\,\text{m/s}$. Kuinka kauan kestää, että nopeampi saa hitaamman kiinni?

**Vastaus:** 60,0 s

**Tilanteet:**

- juoksijat: Suoralla juoksuradalla nopeampi juoksija on ${{d}}\,\text{m}$ hitaamman takana. Molemmat juoksevat samaan suuntaan. Nopeamman nopeus on ${{v1}}\,\text{m/s}$ ja hitaamman ${{v2}}\,\text{m/s}$.
- pyorailijat: Suoralla tiellä nopeampi pyöräilijä on ${{d}}\,\text{m}$ hitaamman takana. Molemmat polkevat samaan suuntaan. Nopeamman nopeus on ${{v1}}\,\text{m/s}$ ja hitaamman ${{v2}}\,\text{m/s}$.
- veneet: Tyynellä järvellä nopeampi vene on ${{d}}\,\text{m}$ hitaamman takana. Molemmat kulkevat samaan suuntaan. Nopeamman nopeus on ${{v1}}\,\text{m/s}$ ja hitaamman ${{v2}}\,\text{m/s}$.

**Kysymys:** Kuinka kauan kestää, että nopeampi saa hitaamman kiinni?

**Ratkaisu:**

1. **Annettu ja kysytty.** Annettu: välimatka $d={{d}}\,\text{m}$ sekä nopeudet $v_1={{v1}}\,\text{m/s}$ ja $v_2={{v2}}\,\text{m/s}$. Kysytty: aika $t$.
2. **Periaate.** Takana tuleva saa edellä kulkevan kiinni, kun molemmat ovat samassa paikassa samalla hetkellä. Valitaan origo eli nollakohta takana olevan lähtöpaikkaan. Positiivinen suunta on kulkusuunta.
3. **Kaava.** $x_1=v_1t$ ja $x_2=d+v_2t$. Kiinni saamisen hetkellä $x_1=x_2$, joten $v_1t=d+v_2t$. Ratkaise aika: $t=\dfrac{d}{v_1-v_2}$.
4. **Muunnokset.** Ei tarvita: yksiköt ovat $\text{m}$ ja $\text{m/s}$.
5. **Laskeminen.** $t=\dfrac{{{d}}\,\text{m}}{{{v1}}\,\text{m/s}-{{v2}}\,\text{m/s}}$
6. **Vastaus.** $t={{a}}\,\text{s}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovaa numeroa), joten vastauksessa on {{sn}}.
7. **Onko järkevä?** Välimatka lyhenee joka sekunti vain nopeuksien erotuksen verran. Siksi kiinni saaminen kestää kauemmin kuin matka $d$ nopeamman omalla nopeudella.

### Virhepalautteet

- `ko-vahennys`: Vähensit nopeudet toisistaan. Kun liikutaan toisiaan kohti, kummankin liike lyhentää välimatkaa. Siksi nopeudet lasketaan yhteen.
- `ko-yksinopeus`: Käytit vain yhtä nopeutta. Myös toinen liikkuu, joten ota sen nopeus mukaan.
- `sa-summa`: Laskit nopeudet yhteen. Kun molemmat kulkevat samaan suuntaan, edellä kulkeva menee koko ajan pois päin. Siksi välimatka lyhenee vain nopeuksien erotuksen verran.
- `sa-yksinopeus`: Käytit vain nopeamman nopeutta. Edellä kulkeva liikkuu koko ajan eteenpäin, joten ota sen nopeus mukaan.

## Kiihtyvän liikkeen matka (`fy4-r-kiihtyva-matka`)

### Variantti `alkunopeus`

![Piirros (t, v)-koordinaatistossa: nopeus kasvaa tasaisesti arvosta v₀ arvoon v ajassa t. Viivan alla oleva alue on väritetty.](../../../assets/pics/fy4/rutiini-matka.webp)

**Kuvan vaihtoehtoinen teksti:** Piirros (t, v)-koordinaatistossa: nopeus kasvaa tasaisesti arvosta v₀ arvoon v ajassa t. Viivan alla oleva alue on väritetty.

**Esimerkki:** Auton nopeus on $4{,}00\,\text{m/s}$. Sitten se kiihdyttää tasaisesti. Kiihtyvyys on $1{,}50\,\text{m/s}^2$ ja kiihdytys kestää $6{,}00\,\text{s}$. Kuinka pitkän matkan se kulkee tänä aikana?

**Vastaus:** 51,0 m

**Tilanteet:**

- auto: Auton nopeus on ${{v0}}\,\text{m/s}$. Sitten se kiihdyttää tasaisesti. Kiihtyvyys on ${{acc}}\,\text{m/s}^2$ ja kiihdytys kestää ${{t}}\,\text{s}$.
- pyora: Pyöräilijän nopeus on ${{v0}}\,\text{m/s}$. Sitten hän kiihdyttää tasaisesti. Kiihtyvyys on ${{acc}}\,\text{m/s}^2$ ja kiihdytys kestää ${{t}}\,\text{s}$.
- raitiovaunu: Raitiovaunun nopeus on ${{v0}}\,\text{m/s}$. Sitten se kiihdyttää tasaisesti. Kiihtyvyys on ${{acc}}\,\text{m/s}^2$ ja kiihdytys kestää ${{t}}\,\text{s}$.

**Kysymys:** Kuinka pitkän matkan se kulkee tänä aikana?

**Ratkaisu:**

1. **Annettu ja kysytty.** Annettu: alkunopeus $v_0={{v0}}\,\text{m/s}$, kiihtyvyys $a={{acc}}\,\text{m/s}^2$ ja aika $t={{t}}\,\text{s}$. Kysytty: matka $s$.
2. **Periaate.** Kun nopeus kasvaa tasaisesti, matka on $(t, v)$-kuvaajan alle jäävä pinta-ala. Siinä on alkunopeuden suorakulmio ja nopeuden kasvun kolmio.
3. **Kaava.** $s=v_0t+\dfrac{1}{2}at^2$
4. **Muunnokset.** Ei tarvita: arvot ovat jo yksiköissä $\text{m/s}$, $\text{m/s}^2$ ja $\text{s}$.
5. **Laskeminen.** $s={{v0}}\,\text{m/s}\cdot {{t}}\,\text{s}+\dfrac{1}{2}\cdot {{acc}}\,\text{m/s}^2\cdot({{t}}\,\text{s})^2$
6. **Vastaus.** $s={{a}}\,\text{m}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovaa numeroa), joten vastauksessa on {{sn}}.
7. **Onko järkevä?** Kiihtyvä kappale ehtii pidemmälle kuin kappale, jonka nopeus ei muutu. Siksi tuloksen pitää olla suurempi kuin $v_0t$.

### Variantti `levosta`

**Esimerkki:** Auto lähtee levosta eli paikaltaan ja kiihdyttää tasaisesti. Kiihtyvyys on $2{,}00\,\text{m/s}^2$ ja kiihdytys kestää $5{,}00\,\text{s}$. Kuinka pitkän matkan se kulkee tänä aikana?

**Vastaus:** 25,0 m

**Tilanteet:**

- auto: Auto lähtee levosta eli paikaltaan ja kiihdyttää tasaisesti. Kiihtyvyys on ${{acc}}\,\text{m/s}^2$ ja kiihdytys kestää ${{t}}\,\text{s}$.
- pyora: Pyöräilijä lähtee levosta eli paikaltaan ja kiihdyttää tasaisesti. Kiihtyvyys on ${{acc}}\,\text{m/s}^2$ ja kiihdytys kestää ${{t}}\,\text{s}$.
- kelkka: Kelkka lähtee mäessä levosta eli paikaltaan ja kiihtyy tasaisesti. Kiihtyvyys on ${{acc}}\,\text{m/s}^2$ ja liike kestää ${{t}}\,\text{s}$.

**Kysymys:** Kuinka pitkän matkan se kulkee tänä aikana?

**Ratkaisu:**

1. **Annettu ja kysytty.** Annettu: alkunopeus $v_0=0$, kiihtyvyys $a={{acc}}\,\text{m/s}^2$ ja aika $t={{t}}\,\text{s}$. Kysytty: matka $s$.
2. **Periaate.** Kappale lähtee levosta, joten alkunopeus on nolla. Matka on $(t, v)$-kuvaajan alle jäävän kolmion pinta-ala.
3. **Kaava.** $s=v_0t+\dfrac{1}{2}at^2=\dfrac{1}{2}at^2$
4. **Muunnokset.** Ei tarvita: arvot ovat jo yksiköissä $\text{m/s}^2$ ja $\text{s}$.
5. **Laskeminen.** $s=\dfrac{1}{2}\cdot {{acc}}\,\text{m/s}^2\cdot({{t}}\,\text{s})^2$
6. **Vastaus.** $s={{a}}\,\text{m}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovaa numeroa), joten vastauksessa on {{sn}}.
7. **Onko järkevä?** Matka on puolet siitä, minkä kappale kulkisi, jos sillä olisi koko ajan loppunopeus $at$.

### Virhepalautteet

- `km-puoli`: Puolikas puuttuu. Kiihtyvän osan pinta-ala on kolmio, joten ota siitä puolet: $\dfrac{1}{2}at^2$.
- `km-nelio`: Et korottanut aikaa toiseen potenssiin. Termi on $\dfrac{1}{2}at^2$: nopeuden kasvu $at$ kerrotaan vielä ajalla.
- `km-v0`: Alkunopeus puuttuu. Kappaleella on jo alussa nopeus, joten matkaan kuuluu myös suorakulmio $v_0t$.
- `kl-puoli`: Puolikas puuttuu. Levosta lähtevän matka on kolmion pinta-ala, joten ota siitä puolet: $\dfrac{1}{2}at^2$.
- `kl-nelio`: Et korottanut aikaa toiseen potenssiin. Matka on $\dfrac{1}{2}at^2$.

## Kytketyt kappaleet (`fy4-r-kytketyt`)

### Variantti `kytketyt-a`

![Pöydällä on kärry. Sen massa on m1. Kärrystä lähtee lanka väkipyörän yli riippuvaan punnukseen. Punnuksen massa on m2. Vieressä ovat kärryn ja punnuksen voimakuviot: voimien nuolet N, G1, T1, T2 ja G2.](../../../assets/pics/fy4/rutiini-kytketyt.webp)

**Kuvan vaihtoehtoinen teksti:** Pöydällä on kärry. Sen massa on m1. Kärrystä lähtee lanka väkipyörän yli riippuvaan punnukseen. Punnuksen massa on m2. Vieressä ovat kärryn ja punnuksen voimakuviot: voimien nuolet N, G1, T1, T2 ja G2.

**Esimerkki:** Pöydällä on kevyt kärry. Sen massa on $m_1=$ $0{,}800\,\text{kg}$. Kärryyn on sidottu lanka. Lanka kulkee väkipyörän (pienen pyörän) yli punnukseen. Punnuksen massa on $m_2=$ $0{,}200\,\text{kg}$. Kitkaa (liikettä vastustavaa voimaa pintojen välillä) ja ilmanvastusta ei ole. Lanka on kevyt eikä veny. Väkipyörä on kevyt. Putoamiskiihtyvyys on $g=9{,}81\,\text{m/s}^{2}$. Kuinka suuri on kärryn kiihtyvyys?

**Vastaus:** 1,96 m/s²

**Tilanteet:**

- pieni: Pöydällä on kevyt kärry. Sen massa on $m_1=$ ${{m1}}\,\text{kg}$. Kärryyn on sidottu lanka. Lanka kulkee väkipyörän (pienen pyörän) yli punnukseen. Punnuksen massa on $m_2=$ ${{m2}}\,\text{kg}$. Kitkaa (liikettä vastustavaa voimaa pintojen välillä) ja ilmanvastusta ei ole. Lanka on kevyt eikä veny. Väkipyörä on kevyt. Putoamiskiihtyvyys on $g={{g}}\,\text{m/s}^{2}$.
- kuormattu: Pöydällä on kuormattu kärry. Sen massa on $m_1=$ ${{m1}}\,\text{kg}$. Kärrystä lähtee lanka väkipyörän (pienen pyörän) yli riippuvaan punnukseen. Punnuksen massa on $m_2=$ ${{m2}}\,\text{kg}$. Kitkaa (liikettä vastustavaa voimaa pintojen välillä) ja ilmanvastusta ei ole. Lanka on kevyt eikä veny. Väkipyörä on kevyt. Putoamiskiihtyvyys on $g={{g}}\,\text{m/s}^{2}$.
- mittaus: Fysiikan mittauksessa kärry liikkuu pöydällä. Kärryn massa on $m_1=$ ${{m1}}\,\text{kg}$. Riippuva punnus vetää kärryä langalla, joka kulkee väkipyörän (pienen pyörän) yli. Punnuksen massa on $m_2=$ ${{m2}}\,\text{kg}$. Kitkaa (liikettä vastustavaa voimaa pintojen välillä) ja ilmanvastusta ei ole. Lanka on kevyt eikä veny. Väkipyörä on kevyt. Putoamiskiihtyvyys on $g={{g}}\,\text{m/s}^{2}$.

**Kysymys:** Kuinka suuri on kärryn kiihtyvyys?

**Ratkaisu:**

1. **Annettu ja kysytty.** Annettu: $m_1={{m1}}\,\text{kg}$, $m_2={{m2}}\,\text{kg}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: kiihtyvyys $a$.
2. **Periaate.** Lanka ei veny. Siksi kappaleilla on sama kiihtyvyys $a$. Lanka ja väkipyörä ovat kevyitä. Siksi jännitysvoima $T$ on sama langan molemmissa päissä. Kummallekin kappaleelle kirjoitetaan liikeyhtälö $\Sigma F=ma$ (Newtonin II laki).
3. **Kaava.** Kärry ja punnus: $T=m_1a$ ja $m_2g-T=m_2a$. Kun yhtälöt lasketaan yhteen, $T$ häviää: $m_2g=(m_1+m_2)a$. Siis $a=\dfrac{m_2g}{m_1+m_2}$.
4. **Muunnokset.** Muunnoksia ei tarvita: massat ovat kilogrammoina.
5. **Sijoitus.** $a=\dfrac{ {{m2}}\,\text{kg}\cdot{{g}}\,\text{m/s}^{2} }{ {{m1}}\,\text{kg}+{{m2}}\,\text{kg} }$
6. **Vastaus.** $a={{a}}\,\text{m/s}^{2}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovaa numeroa), joten vastauksessa on {{sn}}.
7. **Onko järkevä?** Kiihtyvyys on pienempi kuin $g$. Punnuksen paino kiihdyttää myös kärryä.

### Variantti `kytketyt-t`

![Pöydällä on kärry. Sen massa on m1. Kärrystä lähtee lanka väkipyörän yli riippuvaan punnukseen. Punnuksen massa on m2. Vieressä ovat kärryn ja punnuksen voimakuviot: voimien nuolet N, G1, T1, T2 ja G2.](../../../assets/pics/fy4/rutiini-kytketyt.webp)

**Kuvan vaihtoehtoinen teksti:** Pöydällä on kärry. Sen massa on m1. Kärrystä lähtee lanka väkipyörän yli riippuvaan punnukseen. Punnuksen massa on m2. Vieressä ovat kärryn ja punnuksen voimakuviot: voimien nuolet N, G1, T1, T2 ja G2.

**Esimerkki:** Pöydällä on kevyt kärry. Sen massa on $m_1=$ $0{,}800\,\text{kg}$. Kärryyn on sidottu lanka. Lanka kulkee väkipyörän (pienen pyörän) yli punnukseen. Punnuksen massa on $m_2=$ $0{,}200\,\text{kg}$. Kitkaa (liikettä vastustavaa voimaa pintojen välillä) ja ilmanvastusta ei ole. Lanka on kevyt eikä veny. Väkipyörä on kevyt. Putoamiskiihtyvyys on $g=9{,}81\,\text{m/s}^{2}$. Kuinka suuri on langan jännitysvoima eli voima, jolla lanka vetää?

**Vastaus:** 1,57 N

**Tilanteet:**

- pieni: Pöydällä on kevyt kärry. Sen massa on $m_1=$ ${{m1}}\,\text{kg}$. Kärryyn on sidottu lanka. Lanka kulkee väkipyörän (pienen pyörän) yli punnukseen. Punnuksen massa on $m_2=$ ${{m2}}\,\text{kg}$. Kitkaa (liikettä vastustavaa voimaa pintojen välillä) ja ilmanvastusta ei ole. Lanka on kevyt eikä veny. Väkipyörä on kevyt. Putoamiskiihtyvyys on $g={{g}}\,\text{m/s}^{2}$.
- kuormattu: Pöydällä on kuormattu kärry. Sen massa on $m_1=$ ${{m1}}\,\text{kg}$. Kärrystä lähtee lanka väkipyörän (pienen pyörän) yli riippuvaan punnukseen. Punnuksen massa on $m_2=$ ${{m2}}\,\text{kg}$. Kitkaa (liikettä vastustavaa voimaa pintojen välillä) ja ilmanvastusta ei ole. Lanka on kevyt eikä veny. Väkipyörä on kevyt. Putoamiskiihtyvyys on $g={{g}}\,\text{m/s}^{2}$.
- mittaus: Fysiikan mittauksessa kärry liikkuu pöydällä. Kärryn massa on $m_1=$ ${{m1}}\,\text{kg}$. Riippuva punnus vetää kärryä langalla, joka kulkee väkipyörän (pienen pyörän) yli. Punnuksen massa on $m_2=$ ${{m2}}\,\text{kg}$. Kitkaa (liikettä vastustavaa voimaa pintojen välillä) ja ilmanvastusta ei ole. Lanka on kevyt eikä veny. Väkipyörä on kevyt. Putoamiskiihtyvyys on $g={{g}}\,\text{m/s}^{2}$.

**Kysymys:** Kuinka suuri on langan jännitysvoima eli voima, jolla lanka vetää?

**Ratkaisu:**

1. **Annettu ja kysytty.** Annettu: $m_1={{m1}}\,\text{kg}$, $m_2={{m2}}\,\text{kg}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: langan jännitysvoima $T$.
2. **Periaate.** Lanka ei veny. Siksi kappaleilla on sama kiihtyvyys $a$. Lanka ja väkipyörä ovat kevyitä. Siksi jännitysvoima $T$ on sama langan molemmissa päissä. Kummallekin kirjoitetaan liikeyhtälö $\Sigma F=ma$.
3. **Kaava.** Kärry ja punnus: $T=m_1a$ ja $m_2g-T=m_2a$. Yhteen laskettuina $a=\dfrac{m_2g}{m_1+m_2}$. Kärryn yhtälöstä saadaan $T=m_1a=\dfrac{m_1m_2g}{m_1+m_2}$.
4. **Muunnokset.** Muunnoksia ei tarvita: massat ovat kilogrammoina.
5. **Sijoitus.** $T=\dfrac{ {{m1}}\cdot{{m2}}\cdot{{g}} }{ {{m1}}+{{m2}} }\,\dfrac{\text{kg}\cdot\text{m}}{\text{s}^{2}}$
6. **Vastaus.** $T={{a}}\,\text{N}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovaa numeroa), joten vastauksessa on {{sn}}.
7. **Onko järkevä?** Jännitysvoima on pienempi kuin punnuksen paino $m_2g$. Punnus kiihtyy alaspäin.

### Virhepalautteet

- `kytketyt-a-vain-karry`: Jaoit vain kärryn massalla. Punnuksen paino kiihdyttää sekä kärryä että punnusta. Siksi jakajassa on yhteismassa $m_1+m_2$.
- `kytketyt-a-karryn-paino`: Käytit voimana kärryn painoa. Kärryn paino ja pöydän tukivoima kumoavat toisensa. Vain punnuksen paino $m_2g$ kiihdyttää kappaleita.
- `kytketyt-t-punnuksen-paino`: Jännitysvoima ei ole punnuksen paino. Punnus kiihtyy alaspäin. Siksi lanka vetää punnusta painoa pienemmällä voimalla. Laske voima liikeyhtälöstä.
- `kytketyt-t-vaara-massa`: Kerroit kiihtyvyyden punnuksen massalla. Kärryn ainoa vaakasuora voima on jännitysvoima. Siksi kärryn liikeyhtälössä on kärryn massa: $T=m_1a$.

## Rekyyli (`fy4-r-rekyyli`)

### Variantti `rekyyli-v`

**Esimerkki:** Kaksi vaunua on aluksi paikallaan vaakasuoralla radalla. Puristettu jousi työntää vaunut erilleen. Vaunun 1 massa on $0{,}600\,\text{kg}$. Vaunun 2 massa on $0{,}400\,\text{kg}$. Vaunu 1 saa nopeuden $1{,}50\,\text{m/s}$. Kitkaa (liikettä vastustavaa voimaa) ei oteta huomioon. Kuinka suuren nopeuden vaunu 2 saa?

**Vastaus:** 2,25 m/s

**Tilanteet:**

- jousi: Kaksi vaunua on aluksi paikallaan vaakasuoralla radalla. Puristettu jousi työntää vaunut erilleen. Vaunun 1 massa on ${{m1}}\,\text{kg}$. Vaunun 2 massa on ${{m2}}\,\text{kg}$. Vaunu 1 saa nopeuden ${{v1}}\,\text{m/s}$. Kitkaa (liikettä vastustavaa voimaa) ei oteta huomioon.
- magneetit: Kahdessa pienessä vaunussa on magneetit, jotka hylkivät (työntävät) toisiaan. Vaunut pidetään vaakasuoralla radalla vastakkain ja päästetään irti. Vaunun 1 massa on ${{m1}}\,\text{kg}$. Vaunun 2 massa on ${{m2}}\,\text{kg}$. Vaunu 1 saa nopeuden ${{v1}}\,\text{m/s}$. Kitkaa ei oteta huomioon.
- liukurit: Ilmatyynyradalla (radalla, jossa vaunu liukuu ilman päällä) on kaksi paikallaan olevaa liukuvaunua. Jousi työntää ne erilleen. Vaunun 1 massa on ${{m1}}\,\text{kg}$. Vaunun 2 massa on ${{m2}}\,\text{kg}$. Vaunu 1 saa nopeuden ${{v1}}\,\text{m/s}$. Kitkaa ei ole.

**Kysymys:** Kuinka suuren nopeuden vaunu 2 saa?

**Ratkaisu:**

1. **Annettu ja kysytty.** Annettu: $m_1={{m1}}\,\text{kg}$, $v_1={{v1}}\,\text{m/s}$, $m_2={{m2}}\,\text{kg}$. Kysytty: vaunun 2 nopeuden suuruus $v_2$.
2. **Periaate.** Ulkopuolisten voimien summa on vaakasuunnassa nolla. Siksi liikemäärä säilyy eli ei muutu. Alussa vaunut ovat paikallaan, joten yhteinen liikemäärä on nolla.
3. **Kaava.** Vaunun 1 suunta on positiivinen: $0=m_1v_1-m_2v_2$. Siis $v_2=\dfrac{m_1v_1}{m_2}$.
4. **Muunnokset.** Muunnoksia ei tarvita: massat ovat kilogrammoina ja nopeus yksikössä $\text{m/s}$.
5. **Sijoitus.** $v_2=\dfrac{ {{m1}}\,\text{kg}\cdot{{v1}}\,\text{m/s} }{ {{m2}}\,\text{kg} }$
6. **Vastaus.** $v_2={{a}}\,\text{m/s}$. Suunta on vastakkainen kuin vaunulla 1. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovaa numeroa), joten vastauksessa on {{sn}}.
7. **Onko järkevä?** Liikemäärät ovat yhtä suuret, $m_2v_2=m_1v_1$. Kevyempi vaunu saa suuremman nopeuden.

### Virhepalautteet

- `rekyyli-v-kaanteinen`: Massojen suhde on väärin päin. Liikemäärät ovat yhtä suuret, $m_1v_1=m_2v_2$. Siksi painavampi vaunu liikkuu hitaammin.
- `rekyyli-v-sama`: Annoit kummallekin vaunulle saman nopeuden. Massat ovat eri suuret. Säilyvä suure on liikemäärä $mv$, ei nopeus.
- `rekyyli-v-yhteismassa`: Jaoit yhteismassalla. Vaunut eivät liiku yhdessä vaan erkanevat. Kummallakin on oma massa ja oma nopeus, ja $m_1v_1=m_2v_2$.

## Kelluminen (`fy4-r-kelluminen`)

### Variantti `kelluminen-upos`

![Kappale kelluu vesiastiassa. Osa kappaleesta on veden alla. Viivat näyttävät koko kappaleen tilavuuden V ja veden alla olevan osan tilavuuden Vsyrj. Vieressä on voimakuvio: noste ylöspäin ja paino alaspäin.](../../../assets/pics/fy4/rutiini-kelluminen.webp)

**Kuvan vaihtoehtoinen teksti:** Kappale kelluu vesiastiassa. Osa kappaleesta on veden alla. Viivat näyttävät koko kappaleen tilavuuden V ja veden alla olevan osan tilavuuden Vsyrj. Vieressä on voimakuvio: noste ylöspäin ja paino alaspäin.

**Esimerkki:** Puupalikka kelluu vedessä. Veden tiheys on $1{,}00\cdot10^{3}\,\text{kg/m}^{3}$. Kappaleen tilavuus on $2{,}40\,\text{dm}^{3}$. Kappaleen tiheys on $650\,\text{kg/m}^{3}$. Kuinka suuri tilavuus kappaleesta on upoksissa eli veden pinnan alla?

**Vastaus:** 1,56 dm³

**Tilanteet:**

- puupalikka: Puupalikka kelluu vedessä. Veden tiheys on $1{,}00\cdot10^{3}\,\text{kg/m}^{3}$. Kappaleen tilavuus on ${{V}}\,\text{dm}^{3}$. Kappaleen tiheys on ${{r}}\,\text{kg/m}^{3}$.
- muovi: Muovikappale kelluu vedessä. Veden tiheys on $1{,}00\cdot10^{3}\,\text{kg/m}^{3}$. Kappaleen tilavuus on ${{V}}\,\text{dm}^{3}$. Kappaleen tiheys on ${{r}}\,\text{kg/m}^{3}$.
- polli: Puupölli kelluu vedessä. Veden tiheys on $1{,}00\cdot10^{3}\,\text{kg/m}^{3}$. Kappaleen tilavuus on ${{V}}\,\text{dm}^{3}$. Kappaleen tiheys on ${{r}}\,\text{kg/m}^{3}$.

**Kysymys:** Kuinka suuri tilavuus kappaleesta on upoksissa eli veden pinnan alla?

**Ratkaisu:**

1. **Annettu ja kysytty.** Annettu: $V={{V}}\,\text{dm}^{3}$, $\rho={{r}}\,\text{kg/m}^{3}$, $\rho_\text{vesi}=1{,}00\cdot10^{3}\,\text{kg/m}^{3}$. Kysytty: upoksissa oleva tilavuus $V_\text{syrj}$.
2. **Periaate.** Kelluva kappale on tasapainossa, $\Sigma\overline{F}=\overline{0}$. Noste ja paino ovat siis yhtä suuret. Arkhimedeen lain mukaan noste on syrjäytetyn (tieltä siirretyn) veden paino.
3. **Kaava.** $F_\text{noste}=G$, eli $\rho_\text{vesi}V_\text{syrj}g=\rho Vg$. Kun $g$ supistetaan, saadaan $V_\text{syrj}=\dfrac{\rho}{\rho_\text{vesi}}\,V$.
4. **Muunnokset.** Muunnoksia ei tarvita: tiheyksien yksiköt supistuvat pois. Tilavuus saadaan yksikössä $\text{dm}^{3}$.
5. **Sijoitus.** $V_\text{syrj}=\dfrac{ {{r}}\,\text{kg/m}^{3} }{1{,}00\cdot10^{3}\,\text{kg/m}^{3}}\cdot{{V}}\,\text{dm}^{3}$
6. **Vastaus.** $V_\text{syrj}={{a}}\,\text{dm}^{3}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovaa numeroa), joten vastauksessa on {{sn}}.
7. **Onko järkevä?** Kappaleen tiheys on pienempi kuin veden. Siksi upoksissa oleva tilavuus $V_\text{syrj}$ on pienempi kuin koko tilavuus $V$.

### Variantti `kelluminen-koko`

![Kappale kelluu vesiastiassa. Osa kappaleesta on veden alla. Viivat näyttävät koko kappaleen tilavuuden V ja veden alla olevan osan tilavuuden Vsyrj. Vieressä on voimakuvio: noste ylöspäin ja paino alaspäin.](../../../assets/pics/fy4/rutiini-kelluminen.webp)

**Kuvan vaihtoehtoinen teksti:** Kappale kelluu vesiastiassa. Osa kappaleesta on veden alla. Viivat näyttävät koko kappaleen tilavuuden V ja veden alla olevan osan tilavuuden Vsyrj. Vieressä on voimakuvio: noste ylöspäin ja paino alaspäin.

**Esimerkki:** Puupalikka kelluu vedessä. Veden tiheys on $1{,}00\cdot10^{3}\,\text{kg/m}^{3}$. Kappaleen tiheys on $650\,\text{kg/m}^{3}$. Pinnan alla olevan osan tilavuus on $1{,}56\,\text{dm}^{3}$. Mikä on koko kappaleen tilavuus?

**Vastaus:** 2,40 dm³

**Tilanteet:**

- puupalikka: Puupalikka kelluu vedessä. Veden tiheys on $1{,}00\cdot10^{3}\,\text{kg/m}^{3}$. Kappaleen tiheys on ${{r}}\,\text{kg/m}^{3}$. Pinnan alla olevan osan tilavuus on ${{vu}}\,\text{dm}^{3}$.
- muovi: Muovikappale kelluu vedessä. Veden tiheys on $1{,}00\cdot10^{3}\,\text{kg/m}^{3}$. Kappaleen tiheys on ${{r}}\,\text{kg/m}^{3}$. Pinnan alla olevan osan tilavuus on ${{vu}}\,\text{dm}^{3}$.
- polli: Puupölli kelluu vedessä. Veden tiheys on $1{,}00\cdot10^{3}\,\text{kg/m}^{3}$. Kappaleen tiheys on ${{r}}\,\text{kg/m}^{3}$. Pinnan alla olevan osan tilavuus on ${{vu}}\,\text{dm}^{3}$.

**Kysymys:** Mikä on koko kappaleen tilavuus?

**Ratkaisu:**

1. **Annettu ja kysytty.** Annettu: $V_\text{syrj}={{vu}}\,\text{dm}^{3}$, $\rho={{r}}\,\text{kg/m}^{3}$, $\rho_\text{vesi}=1{,}00\cdot10^{3}\,\text{kg/m}^{3}$. Kysytty: koko tilavuus $V$.
2. **Periaate.** Kelluva kappale on tasapainossa, $\Sigma\overline{F}=\overline{0}$. Noste ja paino ovat siis yhtä suuret. Arkhimedeen lain mukaan noste on syrjäytetyn (tieltä siirretyn) veden paino.
3. **Kaava.** $F_\text{noste}=G$, eli $\rho_\text{vesi}V_\text{syrj}g=\rho Vg$. Kun $g$ supistetaan, saadaan $V=\dfrac{\rho_\text{vesi}}{\rho}\,V_\text{syrj}$.
4. **Muunnokset.** Muunnoksia ei tarvita: tiheyksien yksiköt supistuvat pois. Tilavuus saadaan yksikössä $\text{dm}^{3}$.
5. **Sijoitus.** $V=\dfrac{1{,}00\cdot10^{3}\,\text{kg/m}^{3}}{ {{r}}\,\text{kg/m}^{3} }\cdot{{vu}}\,\text{dm}^{3}$
6. **Vastaus.** $V={{a}}\,\text{dm}^{3}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovaa numeroa), joten vastauksessa on {{sn}}.
7. **Onko järkevä?** Kappaleen tiheys on pienempi kuin veden. Siksi upoksissa oleva tilavuus $V_\text{syrj}$ on pienempi kuin koko tilavuus $V$.

### Virhepalautteet

- `kelluminen-upos-pinnan-yla`: Laskit veden pinnan yläpuolella olevan osan. Upoksissa olevan osan osuus koko tilavuudesta on $\rho/\rho_\text{vesi}$.
- `kelluminen-upos-kaanteinen`: Tiheyksien suhde on väärin päin. Upoksissa ei voi olla enemmän kuin koko kappale. Osuus on $\rho/\rho_\text{vesi}$.
- `kelluminen-koko-kaanteinen`: Tiheyksien suhde on väärin päin. Koko kappale on suurempi kuin veden alla oleva osa. Jaa siis veden alla oleva tilavuus osuudella $\rho/\rho_\text{vesi}$.
- `kelluminen-koko-pinnan-yla`: Käytit pinnan yläpuolella olevan osan osuutta $1-\rho/\rho_\text{vesi}$. Upoksissa olevan osan osuus on $\rho/\rho_\text{vesi}$.

## Mekaanisen energian häviö (`fy4-r-energiahavio`)

### Variantti `havio-j`

![Energiapylväät ilman lukuja: alussa vain potentiaalienergian pylväs, sitten vastusten tekemä negatiivinen työ W ja lopussa vain liike-energian pylväs, joka on alun pylvästä matalampi työn W verran.](../../../assets/pics/fy4/rutiini-energiahavio.webp)

**Kuvan vaihtoehtoinen teksti:** Energiapylväät ilman lukuja: alussa vain potentiaalienergian pylväs, sitten vastusten tekemä negatiivinen työ W ja lopussa vain liike-energian pylväs, joka on alun pylvästä matalampi työn W verran.

**Esimerkki:** Lapsen massa on $27{,}0\,\text{kg}$. Hän lähtee levosta eli on alussa paikallaan liukumäen huipulla. Hän liukuu pystysuunnassa $2{,}00\,\text{m}$ alaspäin. Alhaalla hänen nopeutensa on $4{,}00\,\text{m/s}$. Käytä arvoa $g=9{,}81\,\text{m/s}^2$. Kuinka paljon mekaanista energiaa muuttuu laskun aikana muiksi energiamuodoiksi? Anna vastaus yksikössä $\text{J}$.

**Vastaus:** 314 J

**Tilanteet:**

- liukumaki: Lapsen massa on ${{m}}\,\text{kg}$. Hän lähtee levosta eli on alussa paikallaan liukumäen huipulla. Hän liukuu pystysuunnassa ${{h}}\,\text{m}$ alaspäin. Alhaalla hänen nopeutensa on ${{v}}\,\text{m/s}$. Käytä arvoa $g={{g}}\,\text{m/s}^2$.
- kelkka: Kelkkailijan ja kelkan yhteismassa (massa yhdessä) on ${{m}}\,\text{kg}$. He lähtevät levosta eli ovat alussa paikallaan. He laskevat rinnettä, jonka korkeusero on ${{h}}\,\text{m}$. Alhaalla nopeus on ${{v}}\,\text{m/s}$. Käytä arvoa $g={{g}}\,\text{m/s}^2$.
- rullalauta: Rullalautailijan ja laudan yhteismassa (massa yhdessä) on ${{m}}\,\text{kg}$. Hän lähtee levosta eli on alussa paikallaan rampin yläreunalla. Hän rullaa pystysuunnassa ${{h}}\,\text{m}$ alaspäin. Alhaalla hänen nopeutensa on ${{v}}\,\text{m/s}$. Käytä arvoa $g={{g}}\,\text{m/s}^2$.

**Kysymys:** Kuinka paljon mekaanista energiaa muuttuu laskun aikana muiksi energiamuodoiksi? Anna vastaus yksikössä $\text{J}$.

**Ratkaisu:**

1. **Annettu ja kysytty.** Annettu: $m={{m}}\,\text{kg}$, $h={{h}}\,\text{m}$, $v={{v}}\,\text{m/s}$, $g={{g}}\,\text{m/s}^2$, alkunopeus nolla. Kysytty: mekaanisen energian häviö $|W|$ yksikössä $\text{J}$.
2. **Periaate.** Valitaan nollataso (korkeus, jossa potentiaalienergia on nolla) alas. Alussa on vain potentiaalienergiaa ja lopussa vain liike-energiaa. Liikettä vastustavat voimat tekevät negatiivisen työn $W$. Siksi mekaaninen energia (liike-energia ja potentiaalienergia yhteensä) pienenee määrän $|W|$. Se muuttuu sisäenergiaksi, joka siirtyy lämpönä ympäristöön.
3. **Kaava.** $mgh+W=\tfrac12mv^2$, joten $|W|=mgh-\tfrac12mv^2$
4. **Muunnokset.** Ei tarvita: kaikki arvot ovat SI-yksiköissä.
5. **Laskeminen.** $E_\text{p}={{m}}\,\text{kg}\cdot{{g}}\,\text{m/s}^2\cdot{{h}}\,\text{m}$ ja $E_\text{k}=\tfrac12\cdot{{m}}\,\text{kg}\cdot({{v}}\,\text{m/s})^2$, joten $|W|=E_\text{p}-E_\text{k}$.
6. **Vastaus.** $|W|={{a}}\,\text{J}$. Massassa, korkeudessa ja nopeudessa on {{sn}} merkitsevää numeroa (tarkkuutta kertovaa numeroa), joten vastauksessa on {{sn}}.
7. **Onko järkevä?** Häviö ja liike-energia ovat yhteensä alun potentiaalienergia: ${{a}}\,\text{J}+\tfrac12\cdot{{m}}\,\text{kg}\cdot({{v}}\,\text{m/s})^2\approx{{m}}\,\text{kg}\cdot{{g}}\,\text{m/s}^2\cdot{{h}}\,\text{m}$.

### Variantti `havio-kj`

![Energiapylväät ilman lukuja: alussa vain potentiaalienergian pylväs, sitten vastusten tekemä negatiivinen työ W ja lopussa vain liike-energian pylväs, joka on alun pylvästä matalampi työn W verran.](../../../assets/pics/fy4/rutiini-energiahavio.webp)

**Kuvan vaihtoehtoinen teksti:** Energiapylväät ilman lukuja: alussa vain potentiaalienergian pylväs, sitten vastusten tekemä negatiivinen työ W ja lopussa vain liike-energian pylväs, joka on alun pylvästä matalampi työn W verran.

**Esimerkki:** Laskettelijan massa varusteineen on $55{,}0\,\text{kg}$. Hän lähtee levosta eli on alussa paikallaan. Hän laskee rinnettä, jonka korkeusero on $4{,}00\,\text{m}$. Alhaalla hänen nopeutensa on $7{,}00\,\text{m/s}$. Käytä arvoa $g=9{,}81\,\text{m/s}^2$. Kuinka paljon mekaanista energiaa muuttuu laskun aikana muiksi energiamuodoiksi? Anna vastaus yksikössä $\text{kJ}$.

**Vastaus:** 0,811 kJ

**Tilanteet:**

- laskija: Laskettelijan massa varusteineen on ${{m}}\,\text{kg}$. Hän lähtee levosta eli on alussa paikallaan. Hän laskee rinnettä, jonka korkeusero on ${{h}}\,\text{m}$. Alhaalla hänen nopeutensa on ${{v}}\,\text{m/s}$. Käytä arvoa $g={{g}}\,\text{m/s}^2$.
- pulkka: Pulkan ja laskijan yhteismassa (massa yhdessä) on ${{m}}\,\text{kg}$. He lähtevät levosta eli ovat alussa paikallaan. He laskevat lumista mäkeä, jonka korkeusero on ${{h}}\,\text{m}$. Alhaalla nopeus on ${{v}}\,\text{m/s}$. Käytä arvoa $g={{g}}\,\text{m/s}^2$.
- pyora: Pyöräilijän ja pyörän yhteismassa (massa yhdessä) on ${{m}}\,\text{kg}$. Hän lähtee levosta eli on alussa paikallaan. Hän rullaa alamäkeä polkematta. Korkeusero on ${{h}}\,\text{m}$ ja nopeus alhaalla ${{v}}\,\text{m/s}$. Käytä arvoa $g={{g}}\,\text{m/s}^2$.

**Kysymys:** Kuinka paljon mekaanista energiaa muuttuu laskun aikana muiksi energiamuodoiksi? Anna vastaus yksikössä $\text{kJ}$.

**Ratkaisu:**

1. **Annettu ja kysytty.** Annettu: $m={{m}}\,\text{kg}$, $h={{h}}\,\text{m}$, $v={{v}}\,\text{m/s}$, $g={{g}}\,\text{m/s}^2$, alkunopeus nolla. Kysytty: mekaanisen energian häviö $|W|$ yksikössä $\text{kJ}$.
2. **Periaate.** Valitaan nollataso (korkeus, jossa potentiaalienergia on nolla) alas. Alussa on vain potentiaalienergiaa ja lopussa vain liike-energiaa. Liikettä vastustavat voimat tekevät negatiivisen työn $W$. Siksi mekaaninen energia (liike-energia ja potentiaalienergia yhteensä) pienenee määrän $|W|$. Se muuttuu sisäenergiaksi, joka siirtyy lämpönä ympäristöön.
3. **Kaava.** $mgh+W=\tfrac12mv^2$, joten $|W|=mgh-\tfrac12mv^2$
4. **Muunnokset.** Tulos muunnetaan kilojouleiksi: $1\,\text{kJ}=1000\,\text{J}$.
5. **Laskeminen.** $E_\text{p}={{m}}\,\text{kg}\cdot{{g}}\,\text{m/s}^2\cdot{{h}}\,\text{m}$ ja $E_\text{k}=\tfrac12\cdot{{m}}\,\text{kg}\cdot({{v}}\,\text{m/s})^2$, joten $|W|=E_\text{p}-E_\text{k}$.
6. **Vastaus.** $|W|={{a}}\,\text{kJ}$. Massassa, korkeudessa ja nopeudessa on {{sn}} merkitsevää numeroa (tarkkuutta kertovaa numeroa), joten vastauksessa on {{sn}}.
7. **Onko järkevä?** Häviö ja liike-energia ovat yhteensä alun potentiaalienergia: ${{a}}\cdot1000\,\text{J}+\tfrac12\cdot{{m}}\,\text{kg}\cdot({{v}}\,\text{m/s})^2\approx{{m}}\,\text{kg}\cdot{{g}}\,\text{m/s}^2\cdot{{h}}\,\text{m}$.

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

![Pallo ennen seinään osumista ja sen jälkeen. Ensin pallo liikkuu kohti seinää, sitten poispäin. Nuoli p on lyhyempi kuin nuoli p₀.](../../../assets/pics/fy4/rutiini-impulssi.webp)

**Kuvan vaihtoehtoinen teksti:** Pallo ennen seinään osumista ja sen jälkeen. Ensin pallo liikkuu kohti seinää, sitten poispäin. Nuoli p on lyhyempi kuin nuoli p₀.

**Esimerkki:** Jalkapallon massa on $0{,}430\,\text{kg}$. Se osuu seinään vaakasuunnassa nopeudella $12{,}0\,\text{m/s}$. Pallo kimpoaa eli ponnahtaa suoraan takaisin nopeudella $8{,}00\,\text{m/s}$. Pallo koskettaa seinää ajan $0{,}0150\,\text{s}$. Kuinka suuren keskimääräisen voiman seinä kohdistaa palloon? Anna vastaus yksikössä $\text{N}$.

**Vastaus:** 573 N

**Tilanteet:**

- jalkapallo: Jalkapallon massa on ${{m}}\,\text{kg}$. Se osuu seinään vaakasuunnassa nopeudella ${{v1}}\,\text{m/s}$. Pallo kimpoaa eli ponnahtaa suoraan takaisin nopeudella ${{v2}}\,\text{m/s}$. Pallo koskettaa seinää ajan ${{dt}}\,\text{s}$.
- kasipallo: Pelaaja heittää käsipallon seinään. Pallon massa on ${{m}}\,\text{kg}$. Pallo osuu seinään vaakasuunnassa nopeudella ${{v1}}\,\text{m/s}$. Se palaa vastakkaiseen suuntaan nopeudella ${{v2}}\,\text{m/s}$. Kosketusaika (aika, jonka pallo koskettaa seinää) on ${{dt}}\,\text{s}$.
- koripallo: Koripallon massa on ${{m}}\,\text{kg}$. Se syötetään eli heitetään vaakasuunnassa seinään nopeudella ${{v1}}\,\text{m/s}$. Pallo kimpoaa eli ponnahtaa suoraan takaisin nopeudella ${{v2}}\,\text{m/s}$. Se koskettaa seinää ajan ${{dt}}\,\text{s}$.
- kumipallo: Kumipallon massa on ${{m}}\,\text{kg}$. Se osuu seinään vaakasuunnassa nopeudella ${{v1}}\,\text{m/s}$. Pallo kimpoaa eli ponnahtaa takaisin nopeudella ${{v2}}\,\text{m/s}$. Törmäys kestää ${{dt}}\,\text{s}$.

**Kysymys:** Kuinka suuren keskimääräisen voiman seinä kohdistaa palloon? Anna vastaus yksikössä $\text{N}$.

**Ratkaisu:**

1. **Annettu ja kysytty.** Annettu: $m={{m}}\,\text{kg}$, nopeus seinää kohti $v_1={{v1}}\,\text{m/s}$, nopeus seinästä poispäin $v_2={{v2}}\,\text{m/s}$, $\Delta t={{dt}}\,\text{s}$. Kysytty: keskimääräinen voima $F$.
2. **Periaate.** Impulssiperiaatteen mukaan seinän voiman impulssi (voima kertaa aika) on yhtä suuri kuin pallon liikemäärän muutos. Valitaan positiiviseksi suunta seinästä poispäin. Silloin pallon nopeus muuttuu arvosta $-v_1$ arvoon $+v_2$.
3. **Kaava.** $F\Delta t=mv_2-(-mv_1)$, joten $F=\dfrac{m(v_1+v_2)}{\Delta t}$
4. **Muunnokset.** Ei tarvita: kaikki arvot ovat SI-yksiköissä.
5. **Laskeminen.** $F=\dfrac{ {{m}}\,\text{kg}\cdot({{v1}}+{{v2}})\,\text{m/s} }{ {{dt}}\,\text{s} }$
6. **Vastaus.** $F={{a}}\,\text{N}$, suunta seinästä poispäin. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovaa numeroa), joten vastauksessa on {{sn}}.
7. **Onko järkevä?** Impulssi vastaa liikemäärän muutosta: ${{a}}\,\text{N}\cdot{{dt}}\,\text{s}\approx{{m}}\,\text{kg}\cdot({{v1}}+{{v2}})\,\text{m/s}$.

### Virhepalautteet

- `vahennetty`: Nopeudet on vähennetty toisistaan. Liikkeen suunta vaihtuu, joten nopeuksilla on vastakkaiset etumerkit ja liikemäärän muutoksen suuruus on $m(v_1+v_2)$.
- `vain-tulonopeus`: Kimpoaminen puuttuu. Pallo ei vain pysähdy: seinän täytyy antaa sille myös liikemäärä $mv_2$ poispäin seinästä.
- `ei-aikaa`: Tämä on liikemäärän muutos (impulssi), ei voima. Keskimääräinen voima on $F=\Delta p/\Delta t$.

## Pysähtymismatka (`fy4-r-pysahtymismatka`)

### Variantti `matka`

![(t, v)-kuvaaja ilman lukuja: nopeus pysyy vakiona reaktioajan ja pienenee sitten tasaisesti nollaan. Kuvaajan alla oleva pinta-ala on jaettu reaktiomatkaan ja jarrutusmatkaan.](../../../assets/pics/fy4/rutiini-pysahtyminen.webp)

**Kuvan vaihtoehtoinen teksti:** (t, v)-kuvaaja ilman lukuja: nopeus pysyy vakiona reaktioajan ja pienenee sitten tasaisesti nollaan. Kuvaajan alla oleva pinta-ala on jaettu reaktiomatkaan ja jarrutusmatkaan.

**Esimerkki:** Auto ajaa nopeudella $80{,}0\,\text{km/h}$. Kuljettaja huomaa esteen. Reaktioaika (aika ennen kuin jarrutus alkaa) on $1{,}00\,\text{s}$. Sen jälkeen auto jarruttaa. Hidastuvuus (kuinka paljon nopeus pienenee sekunnissa) on $7{,}00\,\text{m/s}^2$. Kuinka pitkä on pysähtymismatka? Anna vastaus yksikössä $\text{m}$.

**Vastaus:** 57,5 m

**Tilanteet:**

- auto: Auto ajaa nopeudella ${{v}}\,\text{km/h}$. Kuljettaja huomaa esteen. Reaktioaika (aika ennen kuin jarrutus alkaa) on ${{tr}}\,\text{s}$. Sen jälkeen auto jarruttaa. Hidastuvuus (kuinka paljon nopeus pienenee sekunnissa) on ${{d}}\,\text{m/s}^2$.
- mopo: Mopo kulkee nopeudella ${{v}}\,\text{km/h}$. Tielle vierii pallo. Reaktioaika (aika ennen kuin jarrutus alkaa) on ${{tr}}\,\text{s}$. Jarrutuksessa hidastuvuus (kuinka paljon nopeus pienenee sekunnissa) on ${{d}}\,\text{m/s}^2$.
- moottoripyora: Moottoripyörä ajaa nopeudella ${{v}}\,\text{km/h}$. Ajaja huomaa tiellä hirven. Reaktioaika (aika ennen kuin jarrutus alkaa) on ${{tr}}\,\text{s}$. Jarrutuksessa hidastuvuus (kuinka paljon nopeus pienenee sekunnissa) on ${{d}}\,\text{m/s}^2$.
- linja-auto: Linja-auto ajaa nopeudella ${{v}}\,\text{km/h}$. Edessä oleva liikenne pysähtyy. Reaktioaika (aika ennen kuin jarrutus alkaa) on ${{tr}}\,\text{s}$. Sen jälkeen hidastuvuus (kuinka paljon nopeus pienenee sekunnissa) on ${{d}}\,\text{m/s}^2$.

**Kysymys:** Kuinka pitkä on pysähtymismatka? Anna vastaus yksikössä $\text{m}$.

**Ratkaisu:**

1. **Annettu ja kysytty.** Annettu: alkunopeus $v_0={{v}}\,\text{km/h}$, reaktioaika $t_\text{r}={{tr}}\,\text{s}$, hidastuvuus $a={{d}}\,\text{m/s}^2$. Kysytty: pysähtymismatka $s$.
2. **Periaate.** Reaktioajan aikana nopeus pysyy samana. Jarrutuksessa nopeus pienenee tasaisesti nollaan. Pysähtymismatka on reaktiomatka ja jarrutusmatka yhteensä. Ne ovat kaksi pinta-alaa $(t,v)$-kuvaajassa.
3. **Kaava.** $s=s_\text{r}+s_\text{j}=v_0t_\text{r}+\dfrac{v_0^2}{2a}$
4. **Muunnokset.** Nopeus on yksikössä $\text{km/h}$: $v_0=\dfrac{ {{v}} }{3{,}6}\,\text{m/s}$.
5. **Laskeminen.** $s=\dfrac{ {{v}} }{3{,}6}\,\text{m/s}\cdot{{tr}}\,\text{s}+\dfrac{\left(\dfrac{ {{v}} }{3{,}6}\,\text{m/s}\right)^2}{2\cdot{{d}}\,\text{m/s}^2}$
6. **Vastaus.** $s={{a}}\,\text{m}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovaa numeroa), joten vastauksessa on {{sn}}.
7. **Onko järkevä?** Jarrutuksen osuus sopii tasaisesti hidastuvaan liikkeeseen: $2a\left(s-v_0t_\text{r}\right)\approx v_0^2$. Pysähtymismatka on myös pidempi kuin pelkkä reaktiomatka $v_0t_\text{r}$.

### Virhepalautteet

- `ei-muunnosta`: Nopeus on vielä yksikössä $\text{km/h}$. Muunna se ensin: $1\,\text{km/h}=\dfrac{1}{3{,}6}\,\text{m/s}$.
- `vain-jarrutus`: Reaktiomatka puuttuu. Ennen kuin jarrutus alkaa, ajoneuvo kulkee alkunopeudellaan matkan $v_0t_\text{r}$.
- `vain-reaktio`: Jarrutusmatka puuttuu. Reaktioajan jälkeen ajoneuvo kulkee vielä hidastuessaan matkan $\dfrac{v_0^2}{2a}$.
- `ei-puolta`: Jarrutusmatkasta puuttuu kerroin 2 nimittäjästä. Matka on $\dfrac{v_0^2}{2a}$, koska keskinopeus jarrutuksessa on $\dfrac{v_0}{2}$.
