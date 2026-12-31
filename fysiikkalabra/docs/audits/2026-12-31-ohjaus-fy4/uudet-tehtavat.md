# Ehdotus: lisätehtäviä ohuisiin tavoitteisiin (FY4)

**Nämä ovat ehdotuksia. Mitään ei ole lisätty lukuihin.** Opettaja hyväksyy ne ensin (B 1152 kohta 5). Kaikki ovat omia tehtäviä, ei lainattuja. Luvut on laskettu tiedostossa `uudet-tehtavat-luvut.py`. Aineistot ovat esimerkkiaineistoja.

Tasot: perus (1), soveltava (2). Monivalinnassa oikea vaihtoehto on merkitty **(oikea)**; sivulla vaihtoehdot sekoitetaan.

## Tavoitteet, joilla on alle 3 päätehtävää

| Tavoite | Päätehtäviä nyt | Ehdotettu | Sen jälkeen |
|---|---|---|---|
| fy4-2-t1 kiihtyvyyden etumerkki | 1 | 2 (2A, 2B) | 3 |
| fy4-2-t3 putoamiskiihtyvyys mittauksista | 2 | 1 (2C) | 3 |
| fy4-3-t1 Newtonin ensimmäinen laki (3, mutta ohut) | 3 | 1 (3A) | 4 |
| fy4-7-t3 konservatiiviset voimat | 0 | 3 (7A, 7B, 7C) | 3 |
| fy4-9-t3 pysähtymisaika ja voima | 1 | 2 (9A, 9B) | 3 |
| fy4-10-t1 liikemäärän säilyminen | 2 | 1 (10A) | 3 |
| fy4-13-t1 kytkettyjen kappaleiden voimakuviot | 2 | 1 (13A) | 3 |
| fy4-14-t2 voimakuvio ja ilmanvastus | 2 | 1 (14A) | 3 |
| fy4-15-t1 vesi- ja tuulivoimalan toiminta | 1 | 2 (15A, 15B) | 3 |

Yhteensä 14 tehtävää.

## Päällekkäisyys luvun nykyisen sisällön kanssa

Verrattu luvun tehtäviin, esimerkkiin, tarkistuskysymyksiin, lopputehtävään ja teoriaan.

| Ehdotus | Toistaa | Suositus |
|---|---|---|
| 2A | fy4-2:n tarkistus 1 (ylös heitetyn pallon nopeus ja kiihtyvyys lakipisteessä) ja Yleinen virhekäsitys | jätä pois tai vaihda tilanne |
| 9A | fy4-9:n "Sovella uuteen tilanteeseen" (sieppari vetää kättään taaksepäin) | vaihda tilanne |
| 15B, väite 2 | fy4-15:n tarkistus 1 (miksi kaikkea tuulen energiaa ei saada) | vaihda väite 2 |
| 10A | osittain fy4-10:n Johtopäätös (perustelu Newtonin III lailla) | voi pitää: tämä on valinta, siinä kirjoitettu selitys |

Muut eivät toista tehtävää. Teoriateksti käsittelee samoja asioita, mikä kuuluu asiaan (7A–7C, 13A).

Kuvat `kuva-13a.png` ja `kuva-14a.png` ovat luonnoksia (B 815, B 820), tehty tiedostolla `uudet-tehtavat-kuvat.py`. Tehtävään 2A ei ole kuvaajaa, koska se paljastaisi vastauksen.

## fy4-2-t1: kiihtyvyyden etumerkki

### 2A (perus, monivalinta)

Pallo heitetään suoraan ylöspäin, ja positiivinen suunta on ylös. Ilmanvastus jätetään huomiotta. Millainen on pallon kiihtyvyys nousun, lakipisteen ja putoamisen aikana?

- **(oikea)** Negatiivinen koko ajan, myös lakipisteessä.
  - *Palaute:* Oikein: pallon nopeus muuttuu koko lennon ajan alaspäin, joten kiihtyvyys osoittaa alas. Lakipisteessä nopeus on hetken nolla, mutta se muuttuu yhä.
- Positiivinen noustessa ja negatiivinen pudotessa.
  - *Palaute:* Etumerkki ei kerro liikkeen suuntaa vaan nopeuden muutoksen suunnan. Noustessa nopeus ylöspäin pienenee, joten muutos osoittaa alas.
- Negatiivinen noustessa ja positiivinen pudotessa.
  - *Palaute:* Pudotessa nopeus alaspäin kasvaa. Muutos osoittaa edelleen alas, eli kiihtyvyys pysyy negatiivisena.
- Negatiivinen, paitsi lakipisteessä nolla.
  - *Palaute:* Kiihtyvyys on nolla vain, kun nopeus ei muutu. Lakipisteessä nopeus on nolla vain yhden hetken ja muuttuu koko ajan.

**Vihje:** Mieti, mihin suuntaan nopeus muuttuu kussakin kohdassa, ei mihin suuntaan pallo liikkuu.

**Ratkaisu**
**Kysytty:** kiihtyvyyden etumerkki koko lennon ajan.
**Periaate:** Kiihtyvyys on nopeuden muutos jaettuna ajalla, $a = \dfrac{\Delta v}{\Delta t}$. Pallolle vaikuttaa koko lennon ajan vain paino, joten nopeus muuttuu koko ajan alaspäin.
**Mallivastaus:** Kiihtyvyys on negatiivinen koko lennon ajan. Noustessa positiivinen nopeus pienenee, lakipisteessä nopeus vaihtaa merkkiä ja pudotessa negatiivinen nopeus kasvaa suuruudeltaan. Kaikissa kolmessa nopeuden muutos on negatiivinen.

### 2B (soveltava, lasku)

Pyöräilijä ajaa länteen, ja positiivinen suunta on itään. Pyöräilijän nopeus on aluksi $-6{,}0\,\text{m/s}$ ja $4{,}0\,\text{s}$ myöhemmin $-2{,}0\,\text{m/s}$. Laske pyöräilijän kiihtyvyys etumerkkeineen. Kiihtyvyys on vakio.

**Vastaus:** $+1{,}0\,\text{m/s}^2$ (hyväksytään $\pm 0{,}02$). **Palaute oikeasta:** Kiihtyvyys on positiivinen, vaikka pyöräilijä hidastuu: etumerkki kertoo, että nopeus muuttuu itään päin. **Tyypillinen virhe** $-1{,}0$: *Nopeuden muutos on loppunopeus miinus alkunopeus, $-2{,}0\,\text{m/s} - (-6{,}0\,\text{m/s})$.*

**Vihje:** Muista, että alkunopeudenkin etumerkki kuuluu laskuun.

**Ratkaisu**
**Annettu:** $v_1 = -6{,}0\,\text{m/s}$, $v_2 = -2{,}0\,\text{m/s}$, $\Delta t = 4{,}0\,\text{s}$
**Kysytty:** kiihtyvyys $a$
**Periaate:** Kiihtyvyys on vakio, joten se on nopeuden muutos jaettuna ajalla.
**Kaava:** $a = \dfrac{v_2 - v_1}{\Delta t}$
**Muunnokset:** Ei tarvita.
**Sijoitus:** $$\begin{aligned} &a = \dfrac{-2{,}0\,\text{m/s} - (-6{,}0\,\text{m/s})}{4{,}0\,\text{s}} \\ &= 1{,}0\,\text{m/s}^2 \end{aligned}$$
**Vastaus:** $+1{,}0\,\text{m/s}^2$, kaksi merkitsevää numeroa. Kiihtyvyys osoittaa itään.
**Järkevyys:** Pyöräilijä liikkuu länteen ja hidastuu, joten kiihtyvyyden pitää osoittaa itään eli olla positiivinen.

## fy4-2-t3: putoamiskiihtyvyys mittauksista

### 2C (perus, lasku)

Opiskelija pudotti pientä teräskuulaa levosta korkeudelta $1{,}20\,\text{m}$ ja mittasi putoamisajan valoporteilla kolme kertaa. Ilmanvastus jätetään huomiotta. Ajat (esimerkkiaineisto) ovat $0{,}497\,\text{s}$, $0{,}492\,\text{s}$ ja $0{,}493\,\text{s}$. Määritä putoamiskiihtyvyys aikojen keskiarvon avulla.

**Vastaus:** $9{,}83\,\text{m/s}^2$ (hyväksytään $\pm 0{,}02$). **Palaute oikeasta:** Tulos on hyvin lähellä taulukkoarvoa $9{,}81\,\text{m/s}^2$. **Tyypillinen virhe** $4{,}92$: *Levosta lähtevälle $h = \tfrac{1}{2}\,g t^2$. Tarkista, ettei kerroin $2$ jäänyt pois.*

**Vihje:** Laske ensin aikojen keskiarvo ja käytä yhtälöä, joka yhdistää putoamismatkan ja ajan.

**Ratkaisu**
**Annettu:** $h = 1{,}20\,\text{m}$, ajat $0{,}497\,\text{s}$, $0{,}492\,\text{s}$, $0{,}493\,\text{s}$
**Kysytty:** putoamiskiihtyvyys $g$
**Periaate:** Levosta lähtevä kappale putoaa tasaisesti kiihtyvässä liikkeessä, joten $h = \tfrac{1}{2}\,g t^2$. Useamman mittauksen keskiarvo pienentää satunnaisvirhettä.
**Kaava:** $g = \dfrac{2h}{t^2}$
**Muunnokset:** Ei tarvita.
**Sijoitus:** $$\begin{aligned} &t = \dfrac{0{,}497\,\text{s} + 0{,}492\,\text{s} + 0{,}493\,\text{s}}{3} \\ &= 0{,}494\,\text{s} \end{aligned}$$ $$\begin{aligned} &g = \dfrac{2 \cdot 1{,}20\,\text{m}}{(0{,}494\,\text{s})^2} \\ &= 9{,}835\,\text{m/s}^2 \end{aligned}$$
**Vastaus:** $9{,}83\,\text{m/s}^2$, kolme merkitsevää numeroa kuten annetuissa arvoissa.
**Järkevyys:** Arvo eroaa taulukkoarvosta vain noin $0{,}2\,\%$.

## fy4-3-t1: Newtonin ensimmäinen laki

### 3A (perus, monivalinta)

Bussi ajaa suoraa tietä ja jarruttaa äkisti. Seisova matkustaja kallistuu eteenpäin. Mikä selittää tämän?

- **(oikea)** Matkustajan yläruumis jatkaa samalla nopeudella, koska siihen ei vaikuta voimaa, joka hidastaisi sitä yhtä nopeasti kuin bussi hidastaa jalkoja.
  - *Palaute:* Oikein: nopeuden muuttamiseen tarvitaan voima. Lattian kitka hidastaa jalkoja, mutta yläruumiiseen voima välittyy vasta lihasten kautta.
- Jarrutus työntää matkustajaa eteenpäin.
  - *Palaute:* Jarrutusvoima osoittaa taaksepäin. Matkustajaan ei synny mitään eteenpäin työntävää voimaa.
- Matkustajaan vaikuttaa liikkeen voima, joka jää jäljelle bussin jarruttaessa.
  - *Palaute:* Liikkeellä ei ole omaa voimaa. Kappale jatkaa liikettään ilman voimaa, ja voimaa tarvitaan vain nopeuden muuttamiseen.
- Matkustajan paino siirtyy jarrutuksen aikana eteen.
  - *Palaute:* Paino osoittaa aina alaspäin. Eteenpäin kallistuminen johtuu vaakasuorasta liikkeestä, ei painon suunnasta.

**Vihje:** Mikä hidastaa matkustajan jalkoja, ja mikä hidastaisi yläruumista?

**Ratkaisu**
**Kysytty:** miksi matkustaja kallistuu eteenpäin.
**Periaate:** Newtonin ensimmäisen lain mukaan kappaleen nopeus muuttuu vain, jos siihen vaikuttava kokonaisvoima ei ole nolla.
**Mallivastaus:** Lattian kitka ja mahdollinen ote kaiteesta hidastavat matkustajaa, mutta vaikutus kohdistuu ensin jalkoihin tai käsiin. Yläruumis jatkaa hetken aiemmalla nopeudellaan, joten se liikkuu jalkoja edelle ja matkustaja kallistuu eteen.

## fy4-7-t3: konservatiiviset voimat

### 7A (perus, monivalinta)

Mikä seuraavista voimista on konservatiivinen?

- **(oikea)** Paino.
  - *Palaute:* Oikein: painon tekemä työ riippuu vain korkeuserosta, ei reitistä. Siksi painoon liittyy potentiaalienergia.
- Liukukitka.
  - *Palaute:* Liukukitkan työ on sitä suurempi, mitä pidempi reitti on. Mekaaninen energia muuttuu sisäenergiaksi, eikä sitä saada takaisin.
- Ilmanvastus.
  - *Palaute:* Ilmanvastus vastustaa liikettä koko matkan, joten sen työ riippuu reitistä.
- Käden työntövoima.
  - *Palaute:* Työntövoiman voi valita mielivaltaisesti, joten sen työ ei riipu pelkästään alku- ja loppukohdasta.

**Vihje:** Mihin voimaan liittyy potentiaalienergia?

**Ratkaisu**
**Kysytty:** mikä voimista on konservatiivinen.
**Periaate:** Voima on konservatiivinen, jos sen tekemä työ riippuu vain alku- ja loppukohdasta.
**Mallivastaus:** Paino. Kun kappale nostetaan alhaalta ylös mitä tahansa reittiä, painon työ on sama. Liukukitkan ja ilmanvastuksen työ kasvaa reitin pituuden mukana.

### 7B (soveltava, tosi vai epätosi)

Kirja nostetaan lattialta hyllylle. Päättele, mitkä väitteet ovat tosia ja mitkä epätosia.

| Väite | Oikea | Palaute |
|---|---|---|
| Painon tekemä työ on sama, nostetaanpa kirja suoraan tai pitkää kiertotietä. | Tosi | Tosi: painon työ riippuu vain korkeuserosta. |
| Jos kirja liukuu pöytää pitkin, kitkan työ ei riipu reitin pituudesta. | Epätosi | Epätosi: mitä pidempi reitti, sitä suuremman työn kitka tekee. |
| Kun kirja nostetaan ja lasketaan takaisin lähtökohtaan, painon kokonaistyö on nolla. | Tosi | Tosi: noustessa painon työ on negatiivinen ja laskettaessa yhtä suuri positiivinen. |
| Kitkaan liittyy potentiaalienergia, koska kitka tekee työtä. | Epätosi | Epätosi: työn tekeminen ei riitä. Potentiaalienergia liittyy vain voimaan, jonka työ ei riipu reitistä. |

**Vihje:** Mieti, mitä muuttuu, jos reittiä pidennetään.

**Ratkaisu**
**Kysytty:** neljän väitteen totuusarvo.
**Periaate:** Konservatiivisen voiman työ riippuu vain alku- ja loppukohdasta, joten suljetulla reitillä se on nolla.
**Mallivastaus:** Painon työ riippuu vain korkeuserosta, joten väitteet 1 ja 3 ovat tosia. Kitkan työ riippuu reitistä, joten väitteet 2 ja 4 ovat epätosia.

### 7C (soveltava, lasku)

Laatikko liu'utetaan lattialla kohdasta A kohtaan B kahta reittiä. Suora reitti on $3{,}0\,\text{m}$ ja mutkainen $5{,}0\,\text{m}$ pitkä. Lattian kitkavoima laatikkoon on $12\,\text{N}$ molemmilla reiteillä, ja ilmanvastus jätetään huomiotta. Kuinka paljon enemmän mekaanista energiaa muuttuu sisäenergiaksi mutkaisella reitillä kuin suoralla?

**Vastaus:** $24\,\text{J}$ (hyväksytään $\pm 0{,}02$). **Palaute oikeasta:** Kitkan työ riippuu reitistä, joten kitka ei ole konservatiivinen voima. **Tyypillinen virhe** $0$: *Kitkan työ ei riipu vain päätepisteistä. Laske kummankin reitin työ erikseen.*

**Vihje:** Laske kitkan työn suuruus kummallakin reitillä.

**Ratkaisu**
**Annettu:** $F_\mu = 12\,\text{N}$, $s_1 = 3{,}0\,\text{m}$, $s_2 = 5{,}0\,\text{m}$
**Kysytty:** reittien välinen ero muuttuneessa energiassa
**Periaate:** Kitka tekee liikettä vastaan työn, jonka suuruus on $F_\mu s$. Tämän verran mekaanista energiaa muuttuu sisäenergiaksi, joka siirtyy lämpönä ympäristöön.
**Kaava:** $\Delta E = F_\mu s_2 - F_\mu s_1 = F_\mu (s_2 - s_1)$
**Muunnokset:** Ei tarvita.
**Sijoitus:** $$\begin{aligned} &\Delta E = 12\,\text{N} \cdot (5{,}0\,\text{m} - 3{,}0\,\text{m}) \\ &= 24\,\text{J} \end{aligned}$$
**Vastaus:** $24\,\text{J}$, kaksi merkitsevää numeroa. Koska sama alku- ja loppukohta antaa eri työn, kitkaan ei liity potentiaalienergiaa.
**Järkevyys:** Pidempi reitti vie enemmän energiaa, kuten pitääkin.

## fy4-9-t3: pysähtymisaika ja voima

### 9A (perus, monivalinta)

Pesäpallossa koppari vetää käden taaksepäin, kun hän ottaa kovaa lyötyä palloa kiinni. Miksi tämä tekee kiinnioton hellävaraisemmaksi?

- **(oikea)** Pallon pysäyttäminen kestää pidempään, joten sama liikemäärän muutos saadaan pienemmällä voimalla.
  - *Palaute:* Oikein: impulssiperiaatteen mukaan $F\,\Delta t = \Delta p$. Kun $\Delta p$ on sama ja $\Delta t$ suurempi, voima $F$ on pienempi.
- Pallon liikemäärän muutos pienenee.
  - *Palaute:* Pallo pysähtyy molemmissa tapauksissa samasta nopeudesta, joten liikemäärän muutos on sama.
- Pallo antaa kädelle pienemmän impulssin.
  - *Palaute:* Impulssi on yhtä suuri kuin liikemäärän muutos, ja se on sama kummassakin tapauksessa. Vain voima ja aika jakautuvat eri tavalla.
- Kädestä tulee hetkeksi kevyempi.
  - *Palaute:* Käden massa ei muutu. Muutos on pysäyttämiseen kuluvassa ajassa.

**Vihje:** Mikä pysyy samana ja mikä muuttuu, kun käsi liikkuu pallon mukana?

**Ratkaisu**
**Kysytty:** miksi käden vetäminen taaksepäin pienentää voimaa.
**Periaate:** Impulssiperiaate: $F\,\Delta t = \Delta p$, kun $F$ on keskimääräinen kokonaisvoima.
**Mallivastaus:** Pallon liikemäärän muutos on sama, pysäytti käsi sen äkisti tai pehmeästi. Kun käsi liikkuu pallon mukana, pysäytysaika pitenee, joten keskimääräinen voima pienenee samassa suhteessa.

### 9B (soveltava, lasku)

Kananmuna, jonka massa on $60\,\text{g}$, osuu lattiaan nopeudella $4{,}0\,\text{m/s}$ ja pysähtyy kimpoamatta (esimerkkiarvot). Kova lattia pysäyttää sen ajassa $2{,}0\,\text{ms}$ ja vaahtomuovimatto ajassa $80\,\text{ms}$. Kuinka moninkertainen keskimääräinen kokonaisvoima on kovalla lattialla vaahtomuoviin verrattuna?

**Vastaus:** $40$ (hyväksytään $\pm 0{,}02$). **Palaute oikeasta:** Liikemäärän muutos on sama, joten voima on kääntäen verrannollinen pysäytysaikaan. **Tyypillinen virhe** $0{,}025$: *Kysytään, kuinka moninkertainen voima on kovalla lattialla. Lyhyempi aika antaa suuremman voiman.*

**Vihje:** Kirjoita impulssiperiaate kummallekin tapaukselle ja muodosta voimien suhde.

**Ratkaisu**
**Annettu:** $m = 60\,\text{g}$, $v = 4{,}0\,\text{m/s}$, $\Delta t_1 = 2{,}0\,\text{ms}$, $\Delta t_2 = 80\,\text{ms}$
**Kysytty:** suhde $\dfrac{F_1}{F_2}$
**Periaate:** Muna pysähtyy kummassakin tapauksessa, joten liikemäärän muutos on sama. Impulssiperiaate antaa $F = \dfrac{\Delta p}{\Delta t}$.
**Kaava:** $\dfrac{F_1}{F_2} = \dfrac{\Delta p / \Delta t_1}{\Delta p / \Delta t_2} = \dfrac{\Delta t_2}{\Delta t_1}$
**Muunnokset:** Ajat ovat samassa yksikössä, joten muunnoksia ei tarvita.
**Sijoitus:** $$\begin{aligned} &\dfrac{F_1}{F_2} = \dfrac{80\,\text{ms}}{2{,}0\,\text{ms}} \\ &= 40 \end{aligned}$$
**Vastaus:** $40$. Kovalla lattialla voima on noin $40$-kertainen. Suhteeseen ei tarvita munan massaa eikä nopeutta.
**Järkevyys:** Voimat ovat noin $120\,\text{N}$ ja $3{,}0\,\text{N}$.

## fy4-10-t1: liikemäärän säilyminen

### 10A (perus, monivalinta)

Kaksi vaunua törmää suoralla, vaakasuoralla radalla, ja kitka jätetään huomiotta. Miksi vaunujen yhteenlaskettu liikemäärä on törmäyksen jälkeen sama kuin ennen sitä?

- **(oikea)** Vaunut kohdistavat toisiinsa yhtä suuret ja vastakkaiset voimat yhtä pitkän ajan, joten vaunujen liikemäärien muutokset kumoavat toisensa.
  - *Palaute:* Oikein: Newtonin kolmannen lain mukaan voimat ovat yhtä suuret ja vastakkaiset. Siksi $\Delta p_1 = -\Delta p_2$.
- Vaunujen nopeudet eivät muutu törmäyksessä.
  - *Palaute:* Kummankin vaunun nopeus yleensä muuttuu. Säilyvä suure on niiden yhteenlaskettu liikemäärä.
- Kevyempi vaunu saa suuremman voiman, joten raskaampi ei menetä liikemäärää.
  - *Palaute:* Vaunuihin vaikuttaa yhtä suuri voima. Kevyemmän nopeus vain muuttuu enemmän.
- Liike-energia säilyy, joten myös liikemäärä säilyy.
  - *Palaute:* Kimmottomassa törmäyksessä liike-energiaa muuttuu muuksi energiaksi, mutta kokonaisliikemäärä säilyy silti.

**Vihje:** Mitä Newtonin kolmas laki sanoo törmäyksen aikaisista voimista?

**Ratkaisu**
**Kysytty:** miksi kokonaisliikemäärä säilyy.
**Periaate:** Newtonin kolmas laki ja impulssiperiaate.
**Mallivastaus:** Törmäyksen aikana vaunu 1 työntää vaunua 2 voimalla $\overline{F}$ ja vaunu 2 vaunua 1 voimalla $-\overline{F}$ täsmälleen yhtä kauan. Impulssit ovat siksi yhtä suuret ja vastakkaiset, joten vaunujen liikemäärien muutokset ovat yhtä suuret ja vastakkaiset. Ulkoisia vaakasuuntaisia voimia ei ole, joten summa ei muutu.

## fy4-13-t1: kytkettyjen kappaleiden voimakuviot

### 13A (perus, monivalinta)

Kaksi laatikkoa on sidottu toisiinsa kevyellä narulla vaakasuoralla lattialla. Etummaista laatikkoa vedetään vaakasuoraan eteenpäin voimalla $F$. Molempiin vaikuttaa kitka, ja ilmanvastus jätetään huomiotta. Mikä kuvioista A–D on takimmaisen laatikon voimakuvio?

![Voimakuviovaihtoehdot A–D](kuva-13a.png)

- **(oikea)** Kuvio A: Paino, lattian tukivoima, lattian kitkavoima ja narun jännitysvoima eteenpäin.
  - *Palaute:* Oikein: voimakuvioon tulevat vain tähän kappaleeseen kohdistuvat voimat. Voima $F$ koskee etummaista laatikkoa, ja naru välittää vaikutuksen.
- Kuvio B: Paino, tukivoima, kitkavoima ja voima $F$ eteenpäin.
  - *Palaute:* Voima $F$ ei vaikuta takimmaiseen laatikkoon. Siihen vaikuttaa vain narun jännitysvoima.
- Kuvio C: Paino, tukivoima, kitkavoima, jännitysvoima eteenpäin ja voima $F$ eteenpäin.
  - *Palaute:* Voima $F$ kuuluu etummaisen laatikon kuvioon. Takimmaiseen se vaikuttaa vain narun kautta, joten sitä ei merkitä kahdesti.
- Kuvio D: Paino, tukivoima, kitkavoima ja etummaisen laatikon paino.
  - *Palaute:* Etummaisen laatikon paino vaikuttaa etummaiseen laatikkoon, ei takimmaiseen.

**Vihje:** Kysy jokaisesta voimasta, mikä kappale sen kohdistaa juuri takimmaiseen laatikkoon.

**Ratkaisu**
**Kysytty:** takimmaisen laatikon voimat.
**Periaate:** Voimakuvioon piirretään vain ne voimat, joita muut kappaleet kohdistavat tarkasteltavaan kappaleeseen.
**Mallivastaus:** Takimmaiseen laatikkoon vaikuttavat Maa (paino), lattia (tukivoima ja kitka) ja naru (jännitysvoima eteenpäin). Voima $F$ kohdistuu etummaiseen laatikkoon.

## fy4-14-t2: voimakuvio ja ilmanvastus

### 14A (perus, monivalinta)

Pallo heitetään suoraan ylös. Ilma on tyyni. Mikä kuvioista A–D näyttää oikein palloon lakipisteessä vaikuttavat voimat?

![Voimakuviovaihtoehdot A–D](kuva-14a.png)

- **(oikea)** Kuvio A: Vain paino.
  - *Palaute:* Oikein: lakipisteessä pallon nopeus on hetken nolla, joten ilmanvastustakaan ei ole. Paino vaikuttaa koko ajan.
- Kuvio B: Paino alaspäin ja ilmanvastus ylöspäin.
  - *Palaute:* Ilmanvastus syntyy liikkeestä ilman suhteen. Lakipisteessä pallo on hetken paikallaan, joten ilmanvastus on nolla.
- Kuvio C: Paino alaspäin ja ilmanvastus alaspäin.
  - *Palaute:* Noustessa ilmanvastus osoittaa alaspäin, mutta lakipisteessä nopeus on nolla ja ilmanvastus häviää.
- Kuvio D: Ei mitään voimaa, koska pallo pysähtyy hetkeksi.
  - *Palaute:* Pysähtyminen hetkeksi ei poista voimia. Paino jatkaa vaikuttamistaan ja saa pallon putoamaan.

**Vihje:** Mistä ilmanvastus riippuu?

**Ratkaisu**
**Kysytty:** palloon lakipisteessä vaikuttavat voimat.
**Periaate:** Ilmanvastus vastustaa liikettä ja on nolla, kun kappale ei liiku ilman suhteen.
**Mallivastaus:** Palloon vaikuttaa vain paino, koska nopeus on lakipisteessä nolla. Siksi pallon kiihtyvyys on lakipisteessä täsmälleen $g$ alaspäin.

## fy4-15-t1: vesi- ja tuulivoimalan toiminta

### 15A (perus, monivalinta)

Missä järjestyksessä energia muuntuu vesivoimalassa?

- **(oikea)** Veden potentiaalienergia → veden liike-energia → turbiinin pyörimisliikkeen energia → sähköenergia.
  - *Palaute:* Oikein: korkealla oleva vesi virtaa alas, pyörittää turbiinia, ja generaattori muuttaa pyörimisen sähköksi.
- Veden liike-energia → veden potentiaalienergia → sähköenergia → turbiinin pyörimisliikkeen energia.
  - *Palaute:* Ylhäällä olevalla vedellä on ensin potentiaalienergiaa, ja sähkö syntyy vasta turbiinin pyörittäessä generaattoria.
- Sähköenergia → turbiinin pyörimisliikkeen energia → veden potentiaalienergia.
  - *Palaute:* Näin toimisi pumppu. Voimala tuottaa sähköä veden energiasta, ei päinvastoin.
- Veden lämpöenergia → turbiinin pyörimisliikkeen energia → sähköenergia.
  - *Palaute:* Vesivoimalassa energia saadaan veden korkeudesta, ei veden lämpötilasta.

**Vihje:** Missä energiaa on, ennen kuin vesi liikkuu?

**Ratkaisu**
**Kysytty:** vesivoimalan energiamuunnosten järjestys.
**Periaate:** Energia säilyy ja muuntuu muodosta toiseen.
**Mallivastaus:** Yläaltaan vedellä on potentiaalienergiaa. Alas virratessa se muuttuu liike-energiaksi, joka pyörittää turbiinia. Turbiini pyörittää generaattoria, joka tuottaa sähköä. Osa energiasta muuttuu sisäenergiaksi, joka siirtyy lämpönä ympäristöön.

### 15B (soveltava, tosi vai epätosi)

Tarkastellaan tuulivoimalaa. Päättele, mitkä väitteet ovat tosia ja mitkä epätosia.

| Väite | Oikea | Palaute |
|---|---|---|
| Liikkuva ilma pyörittää roottoria, ja roottorin takana ilma liikkuu hitaammin kuin sen edessä. | Tosi | Tosi: ilma luovuttaa osan liike-energiastaan roottorille, joten sen nopeus pienenee. |
| Voimala voi muuttaa kaiken roottorin läpi kulkevan tuulen liike-energian sähköksi. | Epätosi | Epätosi: silloin ilma pysähtyisi roottorin taakse eikä uutta ilmaa pääsisi läpi. |
| Generaattori muuttaa roottorin pyörimisliikkeen energiaa sähköenergiaksi. | Tosi | Tosi: generaattori toimii sähkömagneettisen induktion avulla. |
| Voimala tuottaa sähköä, vaikka ilma ei liikkuisi. | Epätosi | Epätosi: sähkön energia tulee tuulen liike-energiasta, eikä tyynellä sitä ole. |

**Vihje:** Seuraa energiaa: mistä se tulee ja mihin se menee?

**Ratkaisu**
**Kysytty:** neljän väitteen totuusarvo.
**Periaate:** Energia säilyy: voimala vain muuntaa tuulen liike-energiaa.
**Mallivastaus:** Väitteet 1 ja 3 ovat tosia. Väite 2 on epätosi, koska kaiken liike-energian ottaminen pysäyttäisi ilmavirran, ja väite 4 on epätosi, koska energiaa ei synny tyhjästä.
