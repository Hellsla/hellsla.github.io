## fy4-12-L1-01
**Annettu:** $x_\text{A} = 4{,}0\,\text{m} + 2{,}0\,\text{m/s} \cdot t$ ja $x_\text{B} = 24\,\text{m} - 3{,}0\,\text{m/s} \cdot t$ samassa koordinaatistossa
**Kysytty:** kohtaamishetki $t$ yksikössä $\text{s}$
**Periaate:** Kärryt kohtaavat, kun ne ovat samassa paikassa samalla hetkellä. Siksi $x_\text{A} = x_\text{B}$. Paikat ovat ajan lineaarisia funktioita (kuvaaja on suora). Siksi yhtälöllä on yksi ratkaisu.
**Kaava:** Tasaisessa liikkeessä paikka on $x = x_0 + v\,t$. Siksi $x_\text{A} = x_{0\text{A}} + v_\text{A}\,t$ ja $x_\text{B} = x_{0\text{B}} + v_\text{B}\,t$. Kun kärryt kohtaavat, niiden paikat ovat samat: $x_\text{A} = x_\text{B}$, eli $x_{0\text{A}} + v_\text{A}\,t = x_{0\text{B}} + v_\text{B}\,t$. Viedään termit $t$ vasemmalle ja muut termit oikealle: $(v_\text{A} - v_\text{B})\,t = x_{0\text{B}} - x_{0\text{A}}$, joten $t = \dfrac{x_{0\text{B}} - x_{0\text{A}}}{v_\text{A} - v_\text{B}}$
**Muunnokset:** Paikat ovat metreinä ja nopeudet yksikössä $\text{m/s}$, joten tulos tulee sekunteina. Muunnoksia ei tarvita.
**Sijoitus:** $t = \dfrac{24\,\text{m} - 4{,}0\,\text{m}}{2{,}0\,\text{m/s} - (-3{,}0\,\text{m/s})} = \dfrac{20\,\text{m}}{5{,}0\,\text{m/s}} = 4{,}0\,\text{s}$
**Vastaus:** $4{,}0\,\text{s}$. Vastauksessa on kaksi merkitsevää numeroa, koska nopeuksissakin ($2{,}0\,\text{m/s}$ ja $3{,}0\,\text{m/s}$) on kaksi.
**Järkevyys:** Sijoitetaan aika molempiin paikkoihin: $x_\text{A} = 4{,}0\,\text{m} + 2{,}0\,\text{m/s} \cdot 4{,}0\,\text{s} = 12\,\text{m}$ ja $x_\text{B} = 24\,\text{m} - 3{,}0\,\text{m/s} \cdot 4{,}0\,\text{s} = 12\,\text{m}$. Paikat ovat samat, joten kärryt kohtaavat. Aika on positiivinen, joten kohtaaminen tapahtuu lähdön jälkeen.

## fy4-12-L1-02
**Annettu:** pyöräilijä $x_0 = 0$, $v_\text{P} = 8{,}0\,\text{m/s}$; juoksija $x_0 = 60\,\text{m}$, $v_\text{R} = 5{,}0\,\text{m/s}$; molemmat liikkuvat tasaisesti samaan suuntaan
**Kysytty:** hetki $t$, jolloin pyöräilijä saavuttaa juoksijan, yksikössä $\text{s}$
**Periaate:** Saavuttaminen on kohtaaminen, eli paikat ovat yhtä suuret. Molemmat liikkuvat tasaisesti, joten kummallekin pätee $x = x_0 + v\,t$. Pyöräilijä on nopeampi, joten hän saavuttaa juoksijan.
**Kaava:** Tasaisessa liikkeessä $x = x_0 + v\,t$. Siksi $x_\text{P} = v_\text{P}\,t$ ja $x_\text{R} = x_{0\text{R}} + v_\text{R}\,t$. Kun pyöräilijä saavuttaa juoksijan, paikat ovat samat: $x_\text{P} = x_\text{R}$, eli $v_\text{P}\,t = x_{0\text{R}} + v_\text{R}\,t$. Siitä $(v_\text{P} - v_\text{R})\,t = x_{0\text{R}}$ ja $t = \dfrac{x_{0\text{R}}}{v_\text{P} - v_\text{R}}$
**Muunnokset:** Kaikki suureet ovat SI-yksiköissä, joten muunnoksia ei tarvita.
**Sijoitus:** $t = \dfrac{60\,\text{m}}{8{,}0\,\text{m/s} - 5{,}0\,\text{m/s}} = \dfrac{60\,\text{m}}{3{,}0\,\text{m/s}} = 20\,\text{s}$
**Vastaus:** $20\,\text{s}$. Vastauksessa on kaksi merkitsevää numeroa kuten nopeuksissa.
**Järkevyys:** Pyöräilijä lähestyy juoksijaa $3{,}0\,\text{m}$ joka sekunti, joten $60\,\text{m}$ vie $20\,\text{s}$. Tarkistus: pyöräilijän paikka on $8{,}0\,\text{m/s} \cdot 20\,\text{s} = 160\,\text{m}$ ja juoksijan paikka on $$\begin{aligned} &60\,\text{m} + 5{,}0\,\text{m/s} \cdot 20\,\text{s} \\ &= 160\,\text{m} \end{aligned}$$.

## fy4-12-L1-03
**Annettu:** $x_0 = 0$, $v_0 = 0$, $a = 3{,}0\,\text{m/s}^2$, $t = 4{,}0\,\text{s}$
**Kysytty:** auton paikka $x$ yksikössä $\text{m}$
**Periaate:** Kiihtyvyys on vakio, joten paikka saadaan tasaisesti kiihtyvän liikkeen paikkafunktiosta. Auto lähtee levosta origosta. Siksi alkupaikka ja alkunopeus ovat nolla.
**Kaava:** $x = x_0 + v_0\,t + \tfrac12\,a\,t^2$, ja kun $x_0 = 0$ ja $v_0 = 0$, $x = \tfrac12\,a\,t^2$
**Muunnokset:** Kaikki suureet ovat SI-yksiköissä, ja $\text{m/s}^2 \cdot \text{s}^2 = \text{m}$. Muunnoksia ei tarvita.
**Sijoitus:** $x = \tfrac12 \cdot 3{,}0\,\text{m/s}^2 \cdot (4{,}0\,\text{s})^2 = \tfrac12 \cdot 3{,}0\,\text{m/s}^2 \cdot 16\,\text{s}^2 = 24\,\text{m}$
**Vastaus:** $24\,\text{m}$. Vastauksessa on kaksi merkitsevää numeroa kuten lähtöarvoissa.
**Järkevyys:** Oletetaan, että auto kulkisi koko ajan loppunopeudellaan $3{,}0\,\text{m/s}^2 \cdot 4{,}0\,\text{s} = 12\,\text{m/s}$. Silloin se etenisi $48\,\text{m}$. Levosta lähtevässä tasaisesti kiihtyvässä liikkeessä keskinopeus on puolet loppunopeudesta. Siksi matka on puolet siitä eli $24\,\text{m}$.

## fy4-12-L1-04
**Annettu:** kuvaaja kärryjen paikoista: kärry A lähtee paikasta $0$ ja kärry B paikasta $40\,\text{m}$
**Kysytty:** kohtaamishetki $t$ yksikössä $\text{s}$
**Periaate:** Kärryt ovat samassa paikassa samalla hetkellä siinä pisteessä, jossa $(t,x)$-kuvaajan viivat leikkaavat. Kohtaamishetki on leikkauspisteen vaakakoordinaatti.
**Kuvaajan lukeminen:** Viivat leikkaavat pisteessä, joka on vaakasuoran ruudukkoviivan $x = 30\,\text{m}$ kohdalla. Sieltä pudotetaan pystysuora viiva aika-akselille. Se osuu kohtaan $t = 5{,}0\,\text{s}$, kahden ruudukkoviivan ($4$ ja $6\,\text{s}$) puoliväliin.
**Kaava:** Kärryt kohtaavat, kun niiden paikat ovat samat: $x_\text{A} = x_\text{B}$. Tasaisessa liikkeessä $x = x_0 + v\,t$ ja nopeus on $v = \dfrac{\Delta x}{\Delta t}$. Siksi $x_{0\text{A}} + v_\text{A}\,t = x_{0\text{B}} + v_\text{B}\,t$ ja $t = \dfrac{x_{0\text{B}} - x_{0\text{A}}}{v_\text{A} - v_\text{B}}$. Kuvaajasta $t$ luetaan myös suoraan leikkauspisteen vaakakoordinaattina
**Muunnokset:** Akselit ovat valmiiksi yksiköissä $\text{s}$ ja $\text{m}$, joten muunnoksia ei tarvita.
**Sijoitus:** Luettu pari on $(t;\, x) = (5{,}0\,\text{s};\, 30\,\text{m})$. Tarkistetaan vielä laskemalla kuvaajan päätepisteistä. Kärry A etenee $60\,\text{m}$ ajassa $10\,\text{s}$, joten $v_\text{A} = 6{,}0\,\text{m/s}$. Kärry B siirtyy $40\,\text{m}$:stä $20\,\text{m}$:iin eli $-20\,\text{m}$ ajassa $10\,\text{s}$, joten $v_\text{B} = -2{,}0\,\text{m/s}$. Kaavasta $t = \dfrac{40\,\text{m} - 0}{6{,}0\,\text{m/s} - (-2{,}0\,\text{m/s})} = \dfrac{40\,\text{m}}{8{,}0\,\text{m/s}} = 5{,}0\,\text{s}$.
**Vastaus:** $5{,}0\,\text{s}$. Arvo on luettu kuvaajasta kahden merkitsevän numeron tarkkuudella.
**Järkevyys:** Kohtaamispaikka $x = 6{,}0\,\text{m/s} \cdot 5{,}0\,\text{s} = 30\,\text{m}$ on kummankin lähtöpaikan ($0$ ja $40\,\text{m}$) välissä, kuten pitää. Kärry A on kulkenut $30\,\text{m}$ ja kärry B $10\,\text{m}$. Kärry A on kolme kertaa nopeampi.

## fy4-12-L1-05
**Annettu:** juoksija A: $x_{0\text{A}} = 0$, $v_\text{A} = 3{,}5\,\text{m/s}$; juoksija B: $x_{0\text{B}} = 60\,\text{m}$, $v_\text{B} = -2{,}5\,\text{m/s}$; molemmat liikkuvat tasaisesti
**Kysytty:** kohtaamispaikka $x$ yksikössä $\text{m}$
**Periaate:** Juoksijat kohtaavat, kun ne ovat samassa paikassa samalla hetkellä, joten $x_\text{A} = x_\text{B}$. Kun kohtaamishetki on ratkaistu, kohtaamispaikka on kummankin juoksijan paikka sillä hetkellä. B:n nopeus on negatiivinen. Syy on, että B juoksee A:ta kohti eli negatiiviseen suuntaan.
**Kaava:** Tasaisessa liikkeessä $x = x_0 + v\,t$. Siksi $x_\text{A} = v_\text{A}\,t$ ja $x_\text{B} = x_{0\text{B}} + v_\text{B}\,t$. Kun juoksijat kohtaavat, paikat ovat samat: $x_\text{A} = x_\text{B}$. Siitä $v_\text{A}\,t = x_{0\text{B}} + v_\text{B}\,t$ ja $t = \dfrac{x_{0\text{B}}}{v_\text{A} - v_\text{B}}$. Kohtaamispaikka on A:n paikka sillä hetkellä: $x = v_\text{A}\,t$
**Muunnokset:** Kaikki suureet ovat SI-yksiköissä, joten muunnoksia ei tarvita.
**Sijoitus:** $t = \dfrac{60\,\text{m}}{3{,}5\,\text{m/s} - (-2{,}5\,\text{m/s})} = \dfrac{60\,\text{m}}{6{,}0\,\text{m/s}} = 10\,\text{s}$ ja $x = 3{,}5\,\text{m/s} \cdot 10\,\text{s} = 35\,\text{m}$
**Vastaus:** $35\,\text{m}$. Vastauksessa on kaksi merkitsevää numeroa kuten lähtöarvoissa.
**Järkevyys:** Paikka on juoksijoiden lähtöpaikkojen $0$ ja $60\,\text{m}$ välissä, kuten pitää. B:n paikka samalla hetkellä on $$\begin{aligned} &60\,\text{m} - 2{,}5\,\text{m/s} \cdot 10\,\text{s} \\ &= 35\,\text{m} \end{aligned}$$. A on kulkenut $35\,\text{m}$ ja B $25\,\text{m}$, yhteensä $60\,\text{m}$.

## fy4-12-L2-01
**Annettu:** linja-auto $v_\text{L} = 72\,\text{km/h}$, henkilöauto $v_\text{H} = 90\,\text{km/h}$, henkilöauto on $d = 150\,\text{m}$ takana; molemmat kulkevat tasaisesti samaan suuntaan
**Kysytty:** aika $t$ yksikössä $\text{s}$
**Periaate:** Henkilöauto saavuttaa linja-auton, kun paikat ovat yhtä suuret. Molemmat liikkuvat tasaisesti, joten kummallekin pätee $x = x_0 + v\,t$. Valitaan origo henkilöauton paikaksi lähtöhetkellä.
**Kaava:** Tasaisessa liikkeessä $x = x_0 + v\,t$. Origo on henkilöauton paikka lähtöhetkellä. Siksi $x_\text{H} = v_\text{H}\,t$ ja $x_\text{L} = d + v_\text{L}\,t$. Kun henkilöauto saavuttaa linja-auton, paikat ovat samat: $x_\text{H} = x_\text{L}$, eli $v_\text{H}\,t = d + v_\text{L}\,t$. Siitä $(v_\text{H} - v_\text{L})\,t = d$ ja $t = \dfrac{d}{v_\text{H} - v_\text{L}}$
**Muunnokset:** Muunnetaan nopeudet metreiksi sekunnissa: $90\,\text{km/h} = 90 : 3{,}6\,\text{m/s} = 25\,\text{m/s}$ ja $72\,\text{km/h} = 72 : 3{,}6\,\text{m/s} = 20\,\text{m/s}$.
**Sijoitus:** $t = \dfrac{150\,\text{m}}{25\,\text{m/s} - 20\,\text{m/s}} = \dfrac{150\,\text{m}}{5{,}0\,\text{m/s}} = 30\,\text{s}$
**Vastaus:** $30\,\text{s}$. Vastauksessa on kaksi merkitsevää numeroa kuten nopeuksissa.
**Järkevyys:** Nopeusero on $18\,\text{km/h} = 5{,}0\,\text{m/s}$. Henkilöauto lähestyy siis $5{,}0\,\text{m}$ sekunnissa, ja $150\,\text{m}$ kuluu $30\,\text{s}$:ssa. Tänä aikana henkilöauto ajaa $25\,\text{m/s} \cdot 30\,\text{s} = 750\,\text{m}$ ja linja-auto $$\begin{aligned} &150\,\text{m} + 20\,\text{m/s} \cdot 30\,\text{s} \\ &= 750\,\text{m} \end{aligned}$$.

## fy4-12-L2-02
**Annettu:** asemien väli $D = 12\,\text{km}$, nopeudet $v_1 = 90\,\text{km/h}$ ja $v_2 = 54\,\text{km/h}$ toisiaan kohti, lähtö yhtä aikaa
**Kysytty:** aika $t$ yksikössä $\text{min}$
**Periaate:** Junat kohtaavat, kun ne ovat samassa paikassa samalla hetkellä. Origo on ensimmäisellä asemalla ja positiivinen suunta on toista asemaa kohti: $x_1 = v_1\,t$ ja $x_2 = D - v_2\,t$. Yhtälö $x_1 = x_2$ antaa ajan.
**Kaava:** Tasaisessa liikkeessä $x = x_0 + v\,t$. Origo on ensimmäisellä asemalla ja positiivinen suunta on toista asemaa kohti. Siksi $x_1 = v_1\,t$ ja $x_2 = D - v_2\,t$, missä $v_2$ on toisen junan vauhti. Kun junat kohtaavat, paikat ovat samat: $x_1 = x_2$, eli $v_1\,t = D - v_2\,t$. Siitä $(v_1 + v_2)\,t = D$ ja $t = \dfrac{D}{v_1 + v_2}$
**Muunnokset:** Pidetään pituus kilometreinä ja nopeus yksikössä $\text{km/h}$. Silloin aika tulee tunteina: $t = \dfrac{12\,\text{km}}{144\,\text{km/h}}$. Lopuksi muunnetaan tunnit minuuteiksi, koska $1\,\text{h} = 60\,\text{min}$.
**Sijoitus:** $t = \dfrac{12\,\text{km}}{90\,\text{km/h} + 54\,\text{km/h}} = \dfrac{12\,\text{km}}{144\,\text{km/h}} = 0{,}0833\,\text{h} = 0{,}0833 \cdot 60\,\text{min} = 5{,}0\,\text{min}$
**Vastaus:** $5{,}0\,\text{min}$. Vastauksessa on kaksi merkitsevää numeroa kuten nopeuksissa ($54\,\text{km/h}$).
**Järkevyys:** Junat lähestyvät toisiaan nopeudella $144\,\text{km/h} = 2{,}4\,\text{km/min}$. Siksi $12\,\text{km}$ vie $12 : 2{,}4\,\text{min} = 5{,}0\,\text{min}$. Nopeampi juna kulkee $90\,\text{km/h} \cdot \tfrac{1}{12}\,\text{h} = 7{,}5\,\text{km}$ ja hitaampi juna $4{,}5\,\text{km}$, yhteensä $12\,\text{km}$.

## fy4-12-L2-03
**Annettu:** kärry A: $x_{0\text{A}} = 6{,}0\,\text{m}$, $v_\text{A} = 3{,}0\,\text{m/s}$; kärry B: $x_{0\text{B}} = 42\,\text{m}$, $v_\text{B} = -1{,}0\,\text{m/s}$; molemmat liikkuvat tasaisesti
**Kysytty:** kohtaamishetki $t$ yksikössä $\text{s}$, sekä kuvaajien hahmottelu ja perustelu
**Periaate:** Tasaisessa liikkeessä $x = x_0 + v\,t$, joten $(t,x)$-kuvaaja on suora. Lähtöpaikka on suoran alkupiste ja nopeus on sen kulmakerroin (jyrkkyys). Kärryt kohtaavat, kun ne ovat samassa paikassa samalla hetkellä eli kun suorat leikkaavat.
**Kuvaajan lukeminen:** Hahmotelma tehdään näin. Piirrä aika vaaka-akselille ja paikka pystyakselille. A:n suora alkaa kohdasta $6{,}0\,\text{m}$ ja nousee $3{,}0\,\text{m}$ joka sekunti. B:n suora alkaa ylempää, kohdasta $42\,\text{m}$. Se laskee $1{,}0\,\text{m}$ joka sekunti, koska nopeus on negatiivinen. Nouseva viiva alkaa alempaa ja laskeva ylempää.

Siksi ne kulkevat toisiaan kohti ja leikkaavat. Leikkauspiste kertoo hetken ja paikan, jossa kärryt ovat samassa kohdassa.
**Kaava:** Tasaisessa liikkeessä $x = x_0 + v\,t$. Siksi $x_\text{A} = x_{0\text{A}} + v_\text{A}\,t$ ja $x_\text{B} = x_{0\text{B}} + v_\text{B}\,t$. Kun kärryt kohtaavat, paikat ovat samat: $x_\text{A} = x_\text{B}$, eli $x_{0\text{A}} + v_\text{A}\,t = x_{0\text{B}} + v_\text{B}\,t$. Viedään termit $t$ vasemmalle ja muut termit oikealle: $(v_\text{A} - v_\text{B})\,t = x_{0\text{B}} - x_{0\text{A}}$, joten $t = \dfrac{x_{0\text{B}} - x_{0\text{A}}}{v_\text{A} - v_\text{B}}$
**Muunnokset:** Kaikki suureet ovat SI-yksiköissä, joten muunnoksia ei tarvita.
**Sijoitus:** $t = \dfrac{42\,\text{m} - 6{,}0\,\text{m}}{3{,}0\,\text{m/s} - (-1{,}0\,\text{m/s})} = \dfrac{36\,\text{m}}{4{,}0\,\text{m/s}} = 9{,}0\,\text{s}$
**Vastaus:** $9{,}0\,\text{s}$. Vastauksessa on kaksi merkitsevää numeroa kuten lähtöarvoissa.
**Järkevyys:** A:n paikka hetkellä $9{,}0\,\text{s}$ on $$\begin{aligned} &6{,}0\,\text{m} + 3{,}0\,\text{m/s} \cdot 9{,}0\,\text{s} \\ &= 33\,\text{m} \end{aligned}$$ ja B:n paikka on $$\begin{aligned} &42\,\text{m} - 1{,}0\,\text{m/s} \cdot 9{,}0\,\text{s} \\ &= 33\,\text{m} \end{aligned}$$. Paikat ovat samat, joten leikkauspiste on $(9{,}0\,\text{s};\, 33\,\text{m})$, kuten hahmotelmassa.

## fy4-12-L2-04
**Annettu:** kuvaajasta: kärry A $x_0 = 0$ ja paikka $60\,\text{m}$ hetkellä $10\,\text{s}$; kärry B $x_0 = 40\,\text{m}$ ja paikka $20\,\text{m}$ hetkellä $10\,\text{s}$; liike on tasaista
**Kysytty:** ensimmäinen hetki $t$, jolloin välimatka on $10\,\text{m}$, yksikössä $\text{s}$
**Periaate:** Kärryt liikkuvat tasaisesti, joten kummankin kuvaaja on suora. Nopeus on paikan muutos jaettuna ajan muutoksella. Ennen kohtaamista B on A:n edessä, ja välimatka on $x_\text{B} - x_\text{A}$. Välimatka on $10\,\text{m}$ kaksi kertaa: ensin ennen kohtaamista ja sitten kohtaamisen jälkeen.
**Kuvaajan lukeminen:** Kärryn A suora kulkee pisteestä $(0\,\text{s};\, 0)$ pisteeseen $(10\,\text{s};\, 60\,\text{m})$, joten $v_\text{A} = \dfrac{60\,\text{m} - 0}{10\,\text{s} - 0} = 6{,}0\,\text{m/s}$. Kärryn B suora kulkee pisteestä $(0\,\text{s};\, 40\,\text{m})$ pisteeseen $(10\,\text{s};\, 20\,\text{m})$, joten $v_\text{B} = \dfrac{20\,\text{m} - 40\,\text{m}}{10\,\text{s} - 0} = -2{,}0\,\text{m/s}$.
**Kaava:** Tasaisessa liikkeessä $x = x_0 + v\,t$. Siksi $x_\text{A} = v_\text{A}\,t$ ja $x_\text{B} = x_{0\text{B}} + v_\text{B}\,t$. Kärryjen välimatka on $s = x_\text{B} - x_\text{A} = x_{0\text{B}} + v_\text{B}\,t - v_\text{A}\,t$. Ratkaistaan $t$: $(v_\text{A} - v_\text{B})\,t = x_{0\text{B}} - s$, joten $t = \dfrac{x_{0\text{B}} - s}{v_\text{A} - v_\text{B}}$
**Muunnokset:** Paikat ovat metreinä ja ajat sekunteina, joten muunnoksia ei tarvita.
**Sijoitus:** $t = \dfrac{40\,\text{m} - 10\,\text{m}}{6{,}0\,\text{m/s} - (-2{,}0\,\text{m/s})} = \dfrac{30\,\text{m}}{8{,}0\,\text{m/s}} = 3{,}75\,\text{s}$
**Vastaus:** $3{,}8\,\text{s}$ (kaksi merkitsevää numeroa kuten välimatkassa $10\,\text{m}$). Pyöristämätön arvo on $3{,}75\,\text{s}$.
**Järkevyys:** Välimatka pienenee $8{,}0\,\text{m}$ sekunnissa, ja alussa se on $40\,\text{m}$. Ajassa $3{,}75\,\text{s}$ se pienenee $30\,\text{m}$, joten jäljelle jää $10\,\text{m}$. Hetki on ennen kohtaamista $t = 5{,}0\,\text{s}$, kuten ensimmäiseltä kerralta pitääkin.

## fy4-12-L3-01
**Annettu:** juoksija $x_{0\text{R}} = -8{,}0\,\text{m}$, $v = 5{,}0\,\text{m/s}$ (tasainen); bussi $x_0 = 0$, $v_0 = 0$, $a = 1{,}0\,\text{m/s}^2$
**Kysytty:** ensimmäinen hetki $t$, jolloin juoksija on bussin kohdalla, yksikössä $\text{s}$
**Periaate:** Kohtaaminen: $x_\text{B} = x_\text{R}$. Bussin paikka on $\tfrac12\,a\,t^2$ ja juoksijan paikka on $x_{0\text{R}} + v\,t$. Yhtälö on toisen asteen yhtälö. Molemmat positiiviset juuret ovat kohtaamisia. Ensimmäisellä kerralla juoksija saavuttaa bussin. Toisella kerralla bussi on jo nopeampi ja menee juoksijan ohi.
**Kaava:** Bussi lähtee levosta origosta ja kiihtyy tasaisesti: $x = x_0 + v_0\,t + \tfrac12\,a\,t^2$ antaa $x_\text{B} = \tfrac12\,a\,t^2$. Juoksija liikkuu tasaisesti: $x_\text{R} = x_{0\text{R}} + v\,t$. Kun he kohtaavat, paikat ovat samat: $x_\text{B} = x_\text{R}$, eli $\tfrac12\,a\,t^2 = x_{0\text{R}} + v\,t$ ja $\tfrac12\,a\,t^2 - v\,t - x_{0\text{R}} = 0$. Kertoimet ovat $\tfrac12\,a$, $-v$ ja $-x_{0\text{R}}$. Ratkaisukaavasta saadaan $t = \dfrac{v \pm \sqrt{v^2 + 2\,a\,x_{0\text{R}}}}{a}$. Ensimmäinen kohtaaminen on pienempi juuri $t = \dfrac{v - \sqrt{v^2 + 2\,a\,x_{0\text{R}}}}{a}$
**Muunnokset:** Kaikki suureet ovat SI-yksiköissä, joten muunnoksia ei tarvita.
**Sijoitus:** Juurrettava on $$\begin{aligned} &v^2 + 2\,a\,x_{0\text{R}} \\ &= (5{,}0\,\text{m/s})^2 \\ &+ 2 \cdot 1{,}0\,\text{m/s}^2 \\ &\cdot (-8{,}0\,\text{m}) \\ &= 9{,}0\,\text{m}^2/\text{s}^2 \end{aligned}$$. Siis $t = \dfrac{5{,}0\,\text{m/s} - 3{,}0\,\text{m/s}}{1{,}0\,\text{m/s}^2} = 2{,}0\,\text{s}$
**Vastaus:** $2{,}0\,\text{s}$. Vastauksessa on kaksi merkitsevää numeroa kuten lähtöarvoissa. Suurempi juuri $5{,}0 + 3{,}0 = 8{,}0\,\text{s}$ on hetki, jolloin bussi ohittaa juoksijan.
**Järkevyys:** Juoksija on hetkellä $2{,}0\,\text{s}$ paikassa $$\begin{aligned} &-8{,}0\,\text{m} \\ &+ 5{,}0\,\text{m/s} \cdot 2{,}0\,\text{s} \\ &= 2{,}0\,\text{m} \end{aligned}$$. Bussi on paikassa $\tfrac12 \cdot 1{,}0\,\text{m/s}^2 \cdot (2{,}0\,\text{s})^2 = 2{,}0\,\text{m}$. Bussin nopeus on silloin vasta $2{,}0\,\text{m/s}$. Juoksija on selvästi nopeampi, kuten saavuttamisessa pitääkin.

## fy4-12-L3-02
**Annettu:** bussi $x_{0\text{B}} = 0$, $v_0 = 0$, $a = 0{,}50\,\text{m/s}^2$; juoksija $x_{0\text{R}} = -20\,\text{m}$, $v = 4{,}0\,\text{m/s}$ (tasainen); molemmat kulkevat samaan suuntaan
**Kysytty:** saavuttaako juoksija bussin, ja pienin välimatka $s_\text{min}$ yksikössä $\text{m}$
**Periaate:** Tehtävässä on kaksi ajatusta. Kohtaaminen vaatii, että juurrettava ei ole negatiivinen. Jos kohtaamista ei ole, välimatka on pienimmillään, kun nopeudet ovat yhtä suuret. Ennen sitä juoksija lähestyy bussia, ja sen jälkeen bussi etääntyy.
**Kaava:** Bussi lähtee levosta origosta ja kiihtyy tasaisesti, $x_\text{B} = \tfrac12\,a\,t^2$. Juoksija liikkuu tasaisesti, $x_\text{R} = x_{0\text{R}} + v\,t$. Kohtaamisessa paikat ovat samat: $x_\text{B} = x_\text{R}$, joten $\tfrac12\,a\,t^2 - v\,t - x_{0\text{R}} = 0$. Ratkaisu on olemassa vain, jos juurrettava $v^2 + 2\,a\,x_{0\text{R}}$ ei ole negatiivinen. Jos kohtaamista ei ole, välimatka on $s = x_\text{B} - x_\text{R} = \tfrac12\,a\,t^2 - x_{0\text{R}} - v\,t$. Se on pienimmillään, kun nopeudet ovat yhtä suuret: $a\,t = v$, eli $t = \dfrac{v}{a}$. Sijoitetaan tämä välimatkaan ja sievennetään: $s_\text{min} = -x_{0\text{R}} - \dfrac{v^2}{2\,a}$
**Muunnokset:** Kaikki suureet ovat SI-yksiköissä, joten muunnoksia ei tarvita.
**Sijoitus:** Juurrettava: $$\begin{aligned} &(4{,}0\,\text{m/s})^2 \\ &+ 2 \cdot 0{,}50\,\text{m/s}^2 \\ &\cdot (-20\,\text{m}) \\ &= 16 - 20 \\ &= -4\,\text{m}^2/\text{s}^2 \\ &< 0 \end{aligned}$$, joten juoksija ei saavuta bussia. Nopeudet ovat yhtä suuret hetkellä $t = \dfrac{4{,}0\,\text{m/s}}{0{,}50\,\text{m/s}^2} = 8{,}0\,\text{s}$. Silloin $s_\text{min} = -(-20\,\text{m}) - \dfrac{(4{,}0\,\text{m/s})^2}{2 \cdot 0{,}50\,\text{m/s}^2} = 20\,\text{m} - 16\,\text{m} = 4{,}0\,\text{m}$
**Vastaus:** Juoksija ei saavuta bussia. Hän pääsee lähimmillään $4{,}0\,\text{m}$ päähän. Vastauksessa on kaksi merkitsevää numeroa kuten lähtöarvoissa.
**Järkevyys:** Hetkellä $8{,}0\,\text{s}$ bussi on paikassa $16\,\text{m}$ ja juoksija paikassa $-20\,\text{m} + 32\,\text{m} = 12\,\text{m}$, joten väliä on $4{,}0\,\text{m}$. Hetkillä $6{,}0\,\text{s}$ ja $10\,\text{s}$ väli on $5{,}0\,\text{m}$, joten $4{,}0\,\text{m}$ on pienin. Väli ei mene nollaan.

## fy4-12-L3-03
**Annettu:** skootteri $x_0 = 0$, $v_0 = 0$, $a = 2{,}0\,\text{m/s}^2$ positiiviseen suuntaan; pyöräilijä $x_0 = 180\,\text{m}$, nopeus $-8{,}0\,\text{m/s}$ (vastaan, tasainen)
**Kysytty:** kohtaamishetki $t$ yksikössä $\text{s}$
**Periaate:** Skootterin liike on tasaisesti kiihtyvää ja pyöräilijän liike on tasaista. Ne kulkevat vastakkaisiin suuntiin. Kohtaaminen: $x_\text{S} = x_\text{P}$, kun origo on skootterin lähtöpaikka ja positiivinen suunta on pyöräilijää kohti.
**Kaava:** Skootteri lähtee levosta origosta ja kiihtyy tasaisesti: $x = x_0 + v_0\,t + \tfrac12\,a\,t^2$ antaa $x_\text{S} = \tfrac12\,a\,t^2$. Pyöräilijä liikkuu tasaisesti nopeudella $-v$, missä $v = 8{,}0\,\text{m/s}$ on hänen vauhtinsa: $x_\text{P} = D - v\,t$, missä $D = 180\,\text{m}$. Kun he kohtaavat, paikat ovat samat: $x_\text{S} = x_\text{P}$, eli $\tfrac12\,a\,t^2 = D - v\,t$ ja $\tfrac12\,a\,t^2 + v\,t - D = 0$. Ratkaisukaavasta saadaan $t = \dfrac{-v \pm \sqrt{v^2 + 2\,a\,D}}{a}$. Positiivinen juuri on $t = \dfrac{-v + \sqrt{v^2 + 2\,a\,D}}{a}$
**Muunnokset:** Kaikki suureet ovat SI-yksiköissä, joten muunnoksia ei tarvita.
**Sijoitus:** Juurrettava on $$\begin{aligned} &v^2 + 2\,a\,D = (8{,}0\,\text{m/s})^2 \\ &+ 2 \cdot 2{,}0\,\text{m/s}^2 \cdot 180\,\text{m} \\ &= 784\,\text{m}^2/\text{s}^2 \end{aligned}$$. Siis $t = \dfrac{-8{,}0\,\text{m/s} + 28\,\text{m/s}}{2{,}0\,\text{m/s}^2} = 10\,\text{s}$
**Vastaus:** $10\,\text{s}$. Vastauksessa on kaksi merkitsevää numeroa kuten lähtöarvoissa. Negatiivinen juuri $-18\,\text{s}$ olisi ennen lähtöä, eikä se kuulu tilanteeseen.
**Järkevyys:** Skootteri on ajanut $$\begin{aligned} &\tfrac12 \cdot 2{,}0\,\text{m/s}^2 \cdot (10\,\text{s})^2 \\ &= 100\,\text{m} \end{aligned}$$ ja pyöräilijä $8{,}0\,\text{m/s} \cdot 10\,\text{s} = 80\,\text{m}$. Yhteensä $100\,\text{m} + 80\,\text{m} = 180\,\text{m}$, eli kappaleiden välimatka on kulunut loppuun.

## fy4-12-L1-06
**Kysytty:** mitä $(t,v)$-kuvaajien leikkauspiste kertoo.
**Periaate:** $(t,v)$-kuvaajan piste kertoo kappaleen nopeuden hetkellä $t$. Kun kaksi kuvaajaa leikkaa, kummallakin kappaleella on silloin sama nopeus. Paikan määrää koko aiempi liike, eli nopeuskuvaajan alle jäävä pinta-ala. Yksi nopeuden arvo ei riitä.
**Mallivastaus:** Autojen nopeudet ovat hetkellä $4{,}0\,\text{s}$ yhtä suuret, mutta paikat voivat olla eri. Kohtaamista ei voi lukea tästä kuvaajasta. Leikkauspiste ei ole kohtaaminen. Nopeuskuvaajista kohtaamisen voi päätellä vain pinta-alojen ja lähtöpaikkojen avulla. Väite, että autot ovat samassa paikassa, sekoittaa nopeuden ja paikan. Väite samasta matkasta ei päde, koska matka on pinta-ala eikä yksi arvo.

Väite samoista kiihtyvyyksistä ei päde, koska kiihtyvyys on kulmakerroin. Leikkaavilla viivoilla kulmakertoimet ovat erilaiset.
**Kuvaajan lukeminen:** Vaaka-akselilla on aika ja pystyakselilla nopeus. Leikkauspisteen pystykoordinaatti on kummankin auton yhteinen nopeus. Vaakakoordinaatti on hetki $4{,}0\,\text{s}$.

## fy4-12-L1-07
**Annettu:** kärry A: $x_\text{A} = v_\text{A}\,t$, kun $v_\text{A} = 4{,}0\,\text{m/s}$; kärry B lähtee viiveellä $t_0 = 3{,}0\,\text{s}$ nopeudella $v_\text{B} = 7{,}0\,\text{m/s}$; molemmat samasta paikasta
**Kysytty:** hetki $t$ (A:n lähdöstä laskettuna) yksikössä $\text{s}$
**Periaate:** Kohtaamisessa paikat ovat yhtä suuret. Kun kello näyttää hetkeä $t$, B on liikkunut vasta ajan $t - t_0$. Siksi B:n paikka on $v_\text{B}\,(t - t_0)$.
**Kaava:** Tasaisessa liikkeessä $x = x_0 + v\,t$. B liikkuu vasta ajan $t - t_0$, joten $x_\text{A} = v_\text{A}\,t$ ja $x_\text{B} = v_\text{B}\,(t - t_0)$. Kun kärryt kohtaavat, paikat ovat samat: $x_\text{A} = x_\text{B}$, eli $v_\text{A}\,t = v_\text{B}\,(t - t_0)$. Siitä $(v_\text{B} - v_\text{A})\,t = v_\text{B}\,t_0$ ja $t = \dfrac{v_\text{B}\,t_0}{v_\text{B} - v_\text{A}}$
**Muunnokset:** Kaikki suureet ovat SI-yksiköissä, joten muunnoksia ei tarvita.
**Sijoitus:** $t = \dfrac{7{,}0\,\text{m/s} \cdot 3{,}0\,\text{s}}{7{,}0\,\text{m/s} - 4{,}0\,\text{m/s}} = \dfrac{21\,\text{m}}{3{,}0\,\text{m/s}} = 7{,}0\,\text{s}$
**Vastaus:** $7{,}0\,\text{s}$ A:n lähdöstä laskettuna. Vastauksessa on kaksi merkitsevää numeroa kuten lähtöarvoissa.
**Järkevyys:** A on hetkellä $7{,}0\,\text{s}$ paikassa $4{,}0\,\text{m/s} \cdot 7{,}0\,\text{s} = 28\,\text{m}$. B on paikassa $$\begin{aligned} &7{,}0\,\text{m/s} \cdot (7{,}0\,\text{s} - 3{,}0\,\text{s}) \\ &= 28\,\text{m} \end{aligned}$$. Paikat ovat samat. Kun B lähtee, A on jo $12\,\text{m}$ edellä. B lähestyy nopeudella $3{,}0\,\text{m/s}$, joten $12\,\text{m}$ vie $4{,}0\,\text{s}$. Kohtaaminen on siis hetkellä $3{,}0\,\text{s} + 4{,}0\,\text{s}$.

## fy4-12-L1-08
**Kysytty:** mikä ehto ratkaisee ohitushetken.
**Periaate:** Ohitus on kohtaaminen. Ohitushetkellä A ja B ovat samassa paikassa. Siksi kummankin paikka kirjoitetaan ajan funktiona ja paikat merkitään yhtä suuriksi, $x_\text{A}(t) = x_\text{B}(t)$. Yhtälön ratkaisu antaa hetken.
**Mallivastaus:** Ohitushetkellä kappaleiden paikat ovat yhtä suuret samalla hetkellä, eli ne ovat samassa kohdassa. Yhtä suuret nopeudet eivät ratkaise ohitusta, koska silloin etumatka on suurimmillaan tai pienimmillään, ei nolla. Yhtä suuret kiihtyvyydet eivät liity paikkaan, ja B:llä kiihtyvyys on nolla. Yhtä suuret matkat eivät riitä, jos lähtöpaikat ovat eri. Paikka on lähtöpaikka lisättynä kuljetulla matkalla.

## fy4-12-L2-05
**Annettu:** taulukosta: A: $x_\text{A} = 3{,}0\,\text{m}$ hetkellä $0\,\text{s}$ ja $20{,}4\,\text{m}$ hetkellä $5{,}0\,\text{s}$; B: $x_\text{B} = 45{,}0\,\text{m}$ hetkellä $0\,\text{s}$ ja $32{,}4\,\text{m}$ hetkellä $5{,}0\,\text{s}$; tasainen liike
**Kysytty:** kohtaamishetki $t$ yksikössä $\text{s}$
**Periaate:** Tasaisessa liikkeessä nopeus on paikan muutos jaettuna ajan muutoksella. Kun nopeudet tunnetaan, paikat ovat $x = x_0 + v\,t$. Juoksijat kohtaavat, kun $x_\text{A} = x_\text{B}$. Taulukon pisteet poikkeavat suorasta hieman mittausvirheen takia. Siksi käytetään ensimmäistä ja viimeistä riviä.
**Kuvaajan lukeminen:** Nopeudet taulukon päätepisteistä: $v_\text{A} = \dfrac{20{,}4\,\text{m} - 3{,}0\,\text{m}}{5{,}0\,\text{s} - 0} = 3{,}48\,\text{m/s}$ ja $v_\text{B} = \dfrac{32{,}4\,\text{m} - 45{,}0\,\text{m}}{5{,}0\,\text{s} - 0} = -2{,}52\,\text{m/s}$. B:n nopeus on negatiivinen, koska B juoksee A:ta kohti.
**Kaava:** Tasaisessa liikkeessä $x = x_0 + v\,t$, ja nopeus on $v = \dfrac{\Delta x}{\Delta t}$. Siksi $x_\text{A} = x_{0\text{A}} + v_\text{A}\,t$ ja $x_\text{B} = x_{0\text{B}} + v_\text{B}\,t$. Kun juoksijat kohtaavat, paikat ovat samat: $x_\text{A} = x_\text{B}$, eli $x_{0\text{A}} + v_\text{A}\,t = x_{0\text{B}} + v_\text{B}\,t$, joten $t = \dfrac{x_{0\text{B}} - x_{0\text{A}}}{v_\text{A} - v_\text{B}}$
**Muunnokset:** Kaikki suureet ovat SI-yksiköissä, joten muunnoksia ei tarvita.
**Sijoitus:** $t = \dfrac{45{,}0\,\text{m} - 3{,}0\,\text{m}}{3{,}48\,\text{m/s} - (-2{,}52\,\text{m/s})} = \dfrac{42{,}0\,\text{m}}{6{,}00\,\text{m/s}} = 7{,}0\,\text{s}$
**Vastaus:** $7{,}0\,\text{s}$. Vastauksessa on kaksi merkitsevää numeroa, koska mittauksessa on hajontaa.
**Järkevyys:** Kohtaamispaikka on $$\begin{aligned} &3{,}0\,\text{m} + 3{,}48\,\text{m/s} \cdot 7{,}0\,\text{s} \\ &= 27{,}4\,\text{m} \end{aligned}$$. B:n paikka samalla hetkellä on $$\begin{aligned} &45{,}0\,\text{m} - 2{,}52\,\text{m/s} \cdot 7{,}0\,\text{s} \\ &= 27{,}4\,\text{m} \end{aligned}$$. Paikka on lähtöpaikkojen välissä, kuten pitää. Hetki $7{,}0\,\text{s}$ on myöhemmin kuin taulukon aikaväli. Tulos perustuu siis suoran jatkamiseen. Se on järkevää tasaisessa liikkeessä.

## fy4-12-L2-06
**Annettu:** pyöräilijä $x_{0\text{B}} = 12\,\text{m}$, $v = 4{,}0\,\text{m/s}$ (tasainen); auto $x_0 = 0$, $v_0 = 0$, $a = 2{,}0\,\text{m/s}^2$
**Kysytty:** mikä oppilaan ratkaisussa on väärin; oikea ohitushetki $t$ yksikössä $\text{s}$
**Periaate:** Ohitus on kohtaaminen, jossa paikat ovat yhtä suuret, $x_\text{A} = x_\text{B}$. Auton paikka on $\tfrac12\,a\,t^2$ ja pyöräilijän $x_{0\text{B}} + v\,t$. Auton liike on tasaisesti kiihtyvää, joten yhtälö on toisen asteen yhtälö.
**Kaava:** Auto lähtee levosta origosta ja kiihtyy tasaisesti: $x = x_0 + v_0\,t + \tfrac12\,a\,t^2$ antaa $x_\text{A} = \tfrac12\,a\,t^2$. Pyöräilijä liikkuu tasaisesti: $x_\text{B} = x_{0\text{B}} + v\,t$. Ohituksessa paikat ovat samat: $x_\text{A} = x_\text{B}$, eli $\tfrac12\,a\,t^2 = x_{0\text{B}} + v\,t$ ja $\tfrac12\,a\,t^2 - v\,t - x_{0\text{B}} = 0$. Toisen asteen yhtälön ratkaisukaavasta $t = \dfrac{v \pm \sqrt{v^2 + 2\,a\,x_{0\text{B}}}}{a}$. Positiivinen juuri on $t = \dfrac{v + \sqrt{v^2 + 2\,a\,x_{0\text{B}}}}{a}$
**Muunnokset:** Kaikki suureet ovat SI-yksiköissä, joten muunnoksia ei tarvita.
**Sijoitus:** Juurrettava on $v^2 + 2\,a\,x_{0\text{B}} = 16\,\text{m}^2/\text{s}^2 + 48\,\text{m}^2/\text{s}^2 = 64\,\text{m}^2/\text{s}^2$. Siis $t = \dfrac{4{,}0\,\text{m/s} + 8{,}0\,\text{m/s}}{2{,}0\,\text{m/s}^2} = 6{,}0\,\text{s}$
**Vastaus:** $6{,}0\,\text{s}$, kaksi merkitsevää numeroa kuten lähtöarvoissa.
**Järkevyys:** Auto on hetkellä $6{,}0\,\text{s}$ paikassa $$\begin{aligned} &\tfrac12 \cdot 2{,}0\,\text{m/s}^2 \cdot (6{,}0\,\text{s})^2 \\ &= 36\,\text{m} \end{aligned}$$. Pyöräilijä on paikassa $$\begin{aligned} &12\,\text{m} + 4{,}0\,\text{m/s} \cdot 6{,}0\,\text{s} \\ &= 36\,\text{m} \end{aligned}$$. Paikat ovat samat. Auton nopeus on silloin $12\,\text{m/s}$, kolme kertaa pyöräilijän nopeus. Auto ohittaa siis nopeampana.
**Mallivastaus virheestä:** Oppilas asetti nopeudet yhtä suuriksi. Kohtaamisessa yhtä suuria ovat kuitenkin paikat, ei nopeudet. Oppilaan laskema hetki $2{,}0\,\text{s}$ on hetki, jolloin auton ja pyöräilijän nopeudet ovat yhtä suuret. Silloin auto on paikassa $4{,}0\,\text{m}$ ja pyöräilijä paikassa $20\,\text{m}$. Pyöräilijä on siis $16\,\text{m}$ edellä. Tämä on etumatkan suurin arvo, ei ohitus.

## fy4-12-L2-07
**Annettu:** taulukosta: A: $v_\text{A} = 12{,}0\,\text{m/s}$ koko ajan; B: nopeus kasvaa $4{,}0\,\text{m/s}$ kahdessa sekunnissa, $v_\text{B} = 0$ hetkellä $0\,\text{s}$ ja $20{,}0\,\text{m/s}$ hetkellä $10\,\text{s}$; lähtö samasta paikasta
**Kysytty:** hetki, jolloin välimatka on suurimmillaan, ja välimatka $s_\text{max}$ yksikössä $\text{m}$
**Periaate:** B lähtee samasta paikasta hitaampana, joten A on edellä koko taulukon ajan. Niin kauan kuin $v_\text{A} > v_\text{B}$, välimatka kasvaa. Kun B on nopeampi, välimatka pienenee. Välimatka on siis suurimmillaan, kun nopeudet ovat yhtä suuret. Välimatka on kuvaajien väliin jäävä pinta-ala siihen hetkeen asti.
**Kuvaajan lukeminen:** A:n kuvaaja on vaakasuora viiva kohdassa $12{,}0\,\text{m/s}$. B:n kuvaaja on origosta nouseva suora. Sen kulmakerroin on $a_\text{B} = \dfrac{4{,}0\,\text{m/s}}{2{,}0\,\text{s}} = 2{,}0\,\text{m/s}^2$. Viivat leikkaavat hetkellä $t = 6{,}0\,\text{s}$. Silloin taulukossa kummankin nopeus on $12{,}0\,\text{m/s}$.
**Kaava:** A etenee tasaisesti, $x_\text{A} = v_\text{A}\,t$. B lähtee levosta ja kiihtyy tasaisesti, $x_\text{B} = \tfrac12\,a_\text{B}\,t^2$. Välimatka on $s = x_\text{A} - x_\text{B} = v_\text{A}\,t - \tfrac12\,a_\text{B}\,t^2$. Se on suurimmillaan, kun nopeudet ovat yhtä suuret: $v_\text{A} = a_\text{B}\,t$, eli $t = \dfrac{v_\text{A}}{a_\text{B}}$. Silloin $\tfrac12\,a_\text{B}\,t^2 = \tfrac12\,v_\text{A}\,t$, joten $s_\text{max} = \tfrac12\,t\,v_\text{A}$. Tämä on kuvaajien välisen kolmion pinta-ala
**Muunnokset:** Kaikki suureet ovat SI-yksiköissä, joten muunnoksia ei tarvita.
**Sijoitus:** $t = \dfrac{v_\text{A}}{a_\text{B}} = \dfrac{12{,}0\,\text{m/s}}{2{,}0\,\text{m/s}^2} = 6{,}0\,\text{s}$ ja $s_\text{max} = \tfrac12 \cdot 6{,}0\,\text{s} \cdot 12{,}0\,\text{m/s} = 36\,\text{m}$
**Vastaus:** Suurin välimatka on $36\,\text{m}$, ja se on hetkellä $6{,}0\,\text{s}$. Vastauksessa on kaksi merkitsevää numeroa kuten ajassa $6{,}0\,\text{s}$ ja kiihtyvyydessä $2{,}0\,\text{m/s}^2$.
**Järkevyys:** Paikkojen erotuksesta: A on paikassa $12{,}0\,\text{m/s} \cdot 6{,}0\,\text{s} = 72\,\text{m}$. B on paikassa $$\begin{aligned} &\tfrac12 \cdot 2{,}0\,\text{m/s}^2 \cdot (6{,}0\,\text{s})^2 \\ &= 36\,\text{m} \end{aligned}$$. Ero on siis $36\,\text{m}$. Hetkillä $4{,}0\,\text{s}$ ja $8{,}0\,\text{s}$ ero on kummallakin $32\,\text{m}$, joten $36\,\text{m}$ on suurin.

## fy4-12-L2-08
**Kysytty:** mikä neljästä $(t,v)$-kuvaajasta esittää auton A ja mopon B nopeudet välillä $0 \le t \le 10\,\text{s}$, kun auto hidastaa nopeudesta $20\,\text{m/s}$ hidastuvuudella $2{,}0\,\text{m/s}^2$ ja mopo ajaa tasaisesti nopeudella $12\,\text{m/s}$
**Periaate:** Mopon liike on tasaista, joten sen $(t,v)$-kuvaaja on vaakasuora suora. Auton hidastuvuus on vakio, joten sen nopeus pienenee joka sekunti yhtä paljon: $v = v_0 + a\,t$. Kuvaaja on laskeva suora. Positiivinen suunta on kulkusuunta, joten auton kiihtyvyys on $a = -2{,}0\,\text{m/s}^2$. Nopeuskuvaajien leikkauspiste on hetki, jolloin nopeudet ovat yhtä suuret. Se ei ole kohtaamishetki.
**Mallivastaus:** Oikea on kuvaaja 3. Auton nopeus on

$v_\text{A} = v_{0\text{A}} + a\,t$

$v_\text{A} = 20\,\text{m/s} - 2{,}0\,\text{m/s}^2 \cdot t$

Auto pysähtyy, kun $v_\text{A} = 0$:

$t = \dfrac{20\,\text{m/s}}{2{,}0\,\text{m/s}^2}$, eli $t = 10\,\text{s}$

Nopeudet ovat yhtä suuret, kun $v_\text{A} = 12\,\text{m/s}$:

$t = \dfrac{20\,\text{m/s} - 12\,\text{m/s}}{2{,}0\,\text{m/s}^2}$, eli $t = 4{,}0\,\text{s}$

Kuvaaja 3 kulkee pisteiden $(0;\ 20\,\text{m/s})$, $(4{,}0\,\text{s};\ 12\,\text{m/s})$ ja $(10\,\text{s};\ 0)$ kautta. Kohtaaminen hetkellä $8{,}0\,\text{s}$ ei näy nopeuskuvaajan leikkauspisteenä. Tarkistetaan paikat hetkellä $t = 8{,}0\,\text{s}$:

$x_\text{A} = v_{0\text{A}}\,t + \tfrac{1}{2}\,a\,t^2$

$x_\text{A} = 160\,\text{m} - 64\,\text{m}$, eli $x_\text{A} = 96\,\text{m}$

$x_\text{B} = 12\,\text{m/s} \cdot 8{,}0\,\text{s}$, eli $x_\text{B} = 96\,\text{m}$

Kuvaajassa 2 leikkaus on hetkellä $8{,}0\,\text{s}$. Siinä sekoitetaan sama nopeus ja kohtaaminen. Kuvaajassa 1 nopeus pienenee kaarevasti, vaikka tasaisesti hidastuvan nopeus on suora. Kuvaajassa 4 auto alkaa mopon nopeudella, ikään kuin sama paikka tarkoittaisi samaa nopeutta.

**Kuvaajan lukeminen:** Jokaisesta kuvaajasta luetaan auton nopeus hetkillä $0$, $4\,\text{s}$ ja $10\,\text{s}$. Luetaan myös mopon vaakasuoran suoran korkeus. Vain kuvaajassa 3 auton suora alkaa arvosta $20\,\text{m/s}$. Se leikkaa mopon suoran, $12\,\text{m/s}$, hetkellä $4\,\text{s}$ ja päättyy nollaan hetkellä $10\,\text{s}$.

## fy4-12-L3-04
**Annettu:** molemmat $v_0 = 20\,\text{m/s}$; kuorma-auton pituus $L_\text{k} = 12\,\text{m}$, henkilöauton pituus $L_\text{h} = 5{,}0\,\text{m}$, alkuväli (etupää – takapää) $10\,\text{m}$; henkilöauton kiihtyvyys $a = 1{,}5\,\text{m/s}^2$; vastaantulevan nopeus $v_\text{v} = 20\,\text{m/s}$; nopeusrajoitus $80\,\text{km/h}$
**Kysytty:** ohituksen kesto $t$ ja matka $s_\text{h}$; pienin etäisyys $d$ yksikössä $\text{m}$; loppunopeus rajoitukseen verrattuna
**Periaate:** Tässä on kolme ajatusta. Ensimmäinen: autojen liikkeet kuvataan suhteessa toisiinsa. Kuorma-auto kulkee tasaisesti nopeudella $20\,\text{m/s}$. Henkilöauto aloittaa samasta nopeudesta, joten ero syntyy vain kiihtyvyydestä. Etenemisen ero on $\tfrac12\,a\,t^2$. Toinen: ohitus on valmis, kun etenemisen ero on kolmen matkan summa: etupään ja takapään väli, kuorma-auton pituus ja henkilöauton pituus.

Kolmas: autot eivät ehdi kohdata, jos henkilöauton ja vastaantulevan kulkemat matkat ovat yhteensä enintään $d$.

<svg data-fig="fy4-12/ohitus"></svg>
**Kaava:** Kuorma-auto kulkee tasaisesti, $x_\text{k} = v_0\,t$. Henkilöauto kiihtyy samasta nopeudesta, $x_\text{h} = v_0\,t + \tfrac12\,a\,t^2$. Etenemisen ero on $x_\text{h} - x_\text{k} = \tfrac12\,a\,t^2$. Ohitus on valmis, kun ero on $s_\text{rel} = 10\,\text{m} + L_\text{k} + L_\text{h}$, joten $\tfrac12\,a\,t^2 = s_\text{rel}$ ja $t = \sqrt{\dfrac{2\,s_\text{rel}}{a}}$. Henkilöauton matka on $s_\text{h} = v_0\,t + \tfrac12\,a\,t^2$, vastaantulevan matka on $s_\text{v} = v_\text{v}\,t$ ja $d_\text{min} = s_\text{h} + s_\text{v}$. Loppunopeus on $v = v_0 + a\,t$.
**Muunnokset:** $80\,\text{km/h} = 80 : 3{,}6\,\text{m/s} = 22{,}2\,\text{m/s}$. Muut suureet ovat SI-yksiköissä.
**Sijoitus:** $s_\text{rel} = 10\,\text{m} + 12\,\text{m} + 5{,}0\,\text{m} = 27\,\text{m}$. Siis $t = \sqrt{\dfrac{2 \cdot 27\,\text{m}}{1{,}5\,\text{m/s}^2}} = \sqrt{36\,\text{s}^2} = 6{,}0\,\text{s}$.
Henkilöauton matka:
$$\begin{aligned} &s_\text{h} = 20\,\text{m/s} \cdot 6{,}0\,\text{s} \\ &+ \tfrac12 \cdot 1{,}5\,\text{m/s}^2 \cdot (6{,}0\,\text{s})^2 \\ &= 120\,\text{m} + 27\,\text{m} \\ &= 147\,\text{m} \end{aligned}$$.
Vastaantulevan matka: $s_\text{v} = 20\,\text{m/s} \cdot 6{,}0\,\text{s} = 120\,\text{m}$. Siis $d_\text{min} = 147\,\text{m} + 120\,\text{m} = 267\,\text{m}$.
Loppunopeus: $v = 20\,\text{m/s} + 1{,}5\,\text{m/s}^2 \cdot 6{,}0\,\text{s} = 29\,\text{m/s}$.
**Vastaus:** Pienin etäisyys on noin $d = 270\,\text{m}$. Vastauksessa on kaksi merkitsevää numeroa kuten lähtöarvoissa, ja alaraja pyöristetään ylöspäin. Ohitus kestää $6{,}0\,\text{s}$, ja henkilöauto ajaa sinä aikana $147\,\text{m}$. Etäisyys $300\,\text{m}$ riittää laskennallisesti. Varaa jää $33\,\text{m}$, mutta ohituksen lopussa henkilöauton ja vastaantulevan auton välimatka pienenee nopeudella $49\,\text{m/s}$, joten varaa riittää vain noin $0{,}7\,\text{s}$:n ajaksi $\left(33\,\text{m} : 49\,\text{m/s}\right)$. Loppunopeus $29\,\text{m/s} = 104\,\text{km/h}$ ylittää rajoituksen $80\,\text{km/h}$. Ohitus ei siis ole sallittu, vaikka etäisyys riittäisi.
**Mallivastaus perustelusta:** Ohitusta ei kannata tehdä. Laskennallinen varaväli on liian pieni, koska jo pieni virhe kiihtyvyydessä tai vastaantulevan nopeudessa kuluttaa sen. Lisäksi henkilöauton pitäisi ylittää nopeusrajoitus $80\,\text{km/h}$ noin $24\,\text{km/h}$:lla. Malli olettaa vakiokiihtyvyyden ja tarkat pituudet, joten se on karkea.
**Järkevyys:** Henkilöauto on ajanut $147\,\text{m}$ ja kuorma-auto $20\,\text{m/s} \cdot 6{,}0\,\text{s} = 120\,\text{m}$. Ero on $27\,\text{m}$, kuten tarvitaan. Henkilöauton keskinopeus on $147\,\text{m} : 6{,}0\,\text{s} = 24{,}5\,\text{m/s}$. Se on alkunopeuden $20\,\text{m/s}$ ja loppunopeuden $29\,\text{m/s}$ keskiarvo.

## fy4-12-L3-05
**Annettu:** pyöräilijä: taulukosta $x = 0$ hetkellä $0\,\text{s}$ ja $x = 23{,}9\,\text{m}$ hetkellä $4{,}0\,\text{s}$, tasainen liike; auto lähtee levosta viiveellä $t_0 = 1{,}5\,\text{s}$ pysäytysviivalta, $a = 2{,}0\,\text{m/s}^2$; rajoitus $40\,\text{km/h}$
**Kysytty:** pyöräilijän nopeus $v$; ohituspaikka $x$ (yksikkö $\text{m}$) ja ohitushetki $t$; auton nopeus ohitushetkellä rajoitukseen verrattuna
**Periaate:** Pyöräilijän nopeus saadaan taulukon paikan muutoksesta. Auton liike alkaa hetkellä $t_0$, joten sen liikeaika on $t - t_0$. Ohituksessa paikat ovat yhtä suuret, ja yhtälö on toisen asteen yhtälö. Lopuksi auton nopeus verrataan rajoitukseen. Näin nähdään, onko malli todellisuudessa järkevä.
**Kuvaajan lukeminen:** Taulukon pisteet ovat lähes suoralla. Paikka kasvaa noin $6{,}0\,\text{m}$ joka sekunti, joten liike on tasaista. Päätepisteistä $v = \dfrac{23{,}9\,\text{m} - 0}{4{,}0\,\text{s} - 0} = 5{,}975\,\text{m/s} \approx 6{,}0\,\text{m/s}$.
**Kaava:** Pyöräilijä liikkuu tasaisesti, $x_\text{P} = v\,t$. Auto lähtee levosta hetkellä $t_0$ ja kiihtyy tasaisesti, $x_\text{A} = \tfrac12\,a\,(t - t_0)^2$. Merkitään $\tau = t - t_0$, jolloin $x_\text{P} = v\,(\tau + t_0)$. Ohituksessa paikat ovat samat: $x_\text{P} = x_\text{A}$, eli $\tfrac12\,a\,\tau^2 = v\,(\tau + t_0)$ ja $\tfrac12\,a\,\tau^2 - v\,\tau - v\,t_0 = 0$. Positiivinen juuri on $\tau = \dfrac{v + \sqrt{v^2 + 2\,a\,v\,t_0}}{a}$.
**Muunnokset:** $40\,\text{km/h} = 40 : 3{,}6\,\text{m/s} = 11{,}1\,\text{m/s}$. Muut suureet ovat SI-yksiköissä.
**Sijoitus:** Juurrettava on $$\begin{aligned} &v^2 + 2\,a\,v\,t_0 = 36\,\text{m}^2/\text{s}^2 \\ &+ 2 \cdot 2{,}0 \cdot 6{,}0 \cdot 1{,}5\,\text{m}^2/\text{s}^2 \\ &= 72\,\text{m}^2/\text{s}^2 \end{aligned}$$. Neliöjuuri on $8{,}485\,\text{m/s}$. Siis
$\tau = \dfrac{6{,}0\,\text{m/s} + 8{,}485\,\text{m/s}}{2{,}0\,\text{m/s}^2} = 7{,}243\,\text{s}$,
$t = \tau + t_0 = 7{,}243\,\text{s} + 1{,}5\,\text{s} = 8{,}743\,\text{s}$.
Ohituspaikka:
$x = v\,t = 6{,}0\,\text{m/s} \cdot 8{,}743\,\text{s} = 52{,}5\,\text{m}$.
Auton nopeus ohituksessa: $v_\text{A} = a\,\tau = 2{,}0\,\text{m/s}^2 \cdot 7{,}243\,\text{s} = 14{,}5\,\text{m/s}$.
**Vastaus:** Auto ohittaa pyöräilijän noin $52\,\text{m}$ päässä pysäytysviivasta, hetkellä $t = 8{,}7\,\text{s}$. Vastauksessa on kaksi merkitsevää numeroa kuten nopeudessa ja kiihtyvyydessä. Auton nopeus on silloin $14{,}5\,\text{m/s} \approx 52\,\text{km/h}$. Se ylittää rajoituksen $40\,\text{km/h}$. Malli ei siis noudata rajoitusta.
**Mallivastaus rajoituksen vaikutuksesta:** Malli olettaa, että auto kiihtyy koko ajan samalla kiihtyvyydellä. Rajoitus $11{,}1\,\text{m/s}$ saavutetaan jo $5{,}6\,\text{s}$ kuluttua lähdöstä, ennen laskettua ohitushetkeä. Silloin kiihdytys loppuisi ja auto ajaisi tasaisella nopeudella. Ohitus tapahtuisi myöhemmin ja kauempana kuin laskettu $52\,\text{m}$. Auto on silti pyöräilijää nopeampi ($11{,}1\,\text{m/s} > 6{,}0\,\text{m/s}$), joten se ohittaa lopulta.
**Järkevyys:** Auto on liikkunut $$\begin{aligned} &\tfrac12 \cdot 2{,}0\,\text{m/s}^2 \cdot (7{,}243\,\text{s})^2 \\ &= 52{,}5\,\text{m} \end{aligned}$$. Se on sama kuin pyöräilijän paikka, joten paikat täsmäävät. Auton nopeus $14{,}5\,\text{m/s}$ on suurempi kuin pyöräilijän $6{,}0\,\text{m/s}$, kuten ohituksessa pitää.
