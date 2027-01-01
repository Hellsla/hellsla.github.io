# FY5: ehdotukset uusiksi päätehtäviksi (luonnos opettajalle)

Nämä ovat luonnoksia. Fysiikan ja pedagogiikan katselmoija lukivat ne kerran, ja huomiot on korjattu; korjattuja
tekstejä he eivät ole lukeneet uudestaan. Luonnoksia ei ole lisätty sisältötiedostoihin, niitä ei ole käännetty, ja viiden kuvan luonnokset ovat kansiossa `kuvat/`.
Tehtäviä on 22. Niiden jälkeen jokaisella 13 ohuella tavoitteella olisi kolme päätehtävää. Vaikeustaso ja tunnus
ovat ehdotuksia.

Vaihtoehdot sekoitetaan sivulla, joten ratkaisut viittaavat niiden sisältöön eivätkä kirjaimiin. Kirjaimet
merkitsevät tässä vain luonnoksen vaihtoehtoja. Mistään tehtävästä ei tarvitse hakea arvoja taulukoista. Luvut
ovat esimerkkiarvoja.

| Tunnus | Tavoite | Taso | Tyyppi | Kuva |
|---|---|---|---|---|
| fy5-2-L1-09 | fy5-2-t1 | 1 | monivalinta | kyllä |
| fy5-3-L1-13 | fy5-3-t1 | 1 | monivalinta | – |
| fy5-3-L1-14 | fy5-3-t2 | 1 | monivalinta | kyllä |
| fy5-3-L2-09 | fy5-3-t2 | 2 | monivalinta | kyllä |
| fy5-4-L1-09 | fy5-4-t1 | 1 | monivalinta | kyllä |
| fy5-4-L2-10 | fy5-4-t1 | 2 | monivalinta | – |
| fy5-5-L1-10 | fy5-5-t1 | 1 | monivalinta | – |
| fy5-5-L1-11 | fy5-5-t3 | 1 | monivalinta | – |
| fy5-5-L1-12 | fy5-5-t3 | 1 | monivalinta | – |
| fy5-5-L2-11 | fy5-5-t3 | 2 | monivalinta | – |
| fy5-6-L2-10 | fy5-6-t3 | 2 | monivalinta | – |
| fy5-7-L2-08 | fy5-7-t3 | 2 | monivalinta | taulukko |
| fy5-9-L1-11 | fy5-9-t3 | 1 | lasku | – |
| fy5-9-L2-10 | fy5-9-t3 | 2 | lasku | – |
| fy5-10-L1-11 | fy5-10-t1 | 1 | monivalinta | – |
| fy5-10-L1-12 | fy5-10-t2 | 1 | monivalinta | – |
| fy5-10-L2-10 | fy5-10-t2 | 2 | monivalinta | – |
| fy5-12-L1-09 | fy5-12-t3 | 1 | monivalinta | – |
| fy5-12-L1-10 | fy5-12-t3 | 1 | monivalinta | kyllä |
| fy5-12-L2-11 | fy5-12-t3 | 2 | monivalinta | – |
| fy5-16-L1-10 | fy5-16-t3 | 1 | monivalinta | – |
| fy5-16-L2-11 | fy5-16-t3 | 2 | monivalinta | – |

## fy5-2-L1-09

**Tavoite:** fy5-2-t1 · **Taso:** 1

**Tehtävä:** Kevyt, vaakasuora tanko on levossa. Sen vasempaan päähän, kohtaan A, on ripustettu punnus, jonka paino
on $G_1$, ja oikeaan päähän, kohtaan B, punnus, jonka paino on $G_2$. Tankoa tukee yksi tuki kohdassa O, ja tuen
tukivoiman suuruus on $N$. Etäisyys AO on $r_1$ ja etäisyys OB on $r_2$. Tangon paino jätetään huomiotta, ja
vastapäivään kiertävä momentti on positiivinen. Mitkä ovat tangon tasapainoehdot?

**Vaihtoehdot:**
a) $N - G_1 - G_2 = 0$ ja $G_1 r_1 - G_2 r_2 = 0$ (oikea)
b) $N - G_1 - G_2 = 0$ ja $G_1 r_1 + G_2 r_2 = 0$
c) $N + G_1 + G_2 = 0$ ja $G_1 r_1 - G_2 r_2 = 0$
d) $G_1 - G_2 = 0$ ja $G_1 r_1 - G_2 r_2 = 0$

**Palaute:**
- a) Oikein. Voimien summa on nolla: tuki kannattelee molempia punnuksia. Momenttien summa tuen suhteen on nolla: vasen punnus kiertää tankoa vastapäivään ja oikea myötäpäivään.
- b) Punnusten painot kiertävät tankoa eri suuntiin, joten niiden momenteilla on eri etumerkit. Kahden positiivisen momentin summa ei voi olla nolla.
- c) Tukivoima osoittaa ylöspäin ja painot alaspäin, joten niillä on eri etumerkit. Tässä yhtälössä kaikki voimat lasketaan samaan suuntaan.
- d) Tankoon vaikuttaa kolme pystysuoraa voimaa. Ensimmäisestä yhtälöstä puuttuu tuen tukivoima, ja se vaatisi, että painot ovat yhtä suuret.

**Vihje:** Merkitse kaikki tankoon vaikuttavat voimat. Mihin suuntaan kumpikin paino kiertäisi tankoa tuen ympäri?

**Ratkaisu**
**Kysytty:** tangon tasapainoehdot
**Periaate:** Levossa olevalle kappaleelle pätee $\Sigma\overline{F} = \overline{0}$ ja $\Sigma M = 0$.
**Mallivastaus:** Pystysuunnassa ylöspäin vaikuttaa $N$ ja alaspäin $G_1$ ja $G_2$, joten $N - G_1 - G_2 = 0$.
Kun momentit lasketaan tuen suhteen, tukivoiman varsi on nolla. Punnuksen paino $G_1$ kiertää tankoa vastapäivään
ja punnuksen paino $G_2$ myötäpäivään, joten $G_1 r_1 - G_2 r_2 = 0$.

**Kuva:** [kuvat/fy5-2-L1-09.png](kuvat/fy5-2-L1-09.png): vaakasuora tanko, tuki O, punnukset kohdissa A ja B; etäisyydet $r_1$ ja $r_2$ merkitty. Voimia ei ole piirretty.

## fy5-3-L1-13

**Tavoite:** fy5-3-t1 · **Taso:** 1

**Tehtävä:** Lapsi istuu tasaisesti pyörivässä karusellissa, ja hänen vauhtinsa on koko ajan $2{,}0\,\text{m/s}$.
Opiskelija väittää: ”Lapsen nopeus ei muutu, koska vauhtimittari näyttäisi koko ajan samaa lukemaa.” Miten väite
pitää korjata?

**Vaihtoehdot:**
a) Nopeus on vektori, ja sen suunta kääntyy koko ajan, joten nopeus muuttuu, vaikka vauhti pysyy samana. (oikea)
b) Väite on oikein: kun nopeuden suuruus pysyy samana, nopeus ei voi muuttua.
c) Nopeus muuttuu, koska vauhti vaihtelee hieman kierroksen eri kohdissa.
d) Nopeus ei muutu, koska se osoittaa koko ajan kohti karusellin keskipistettä.

**Palaute:**
- a) Oikein. Nopeudella on suuruus ja suunta. Ympyräradalla suunta on radan tangentin suunta, ja se kääntyy koko ajan.
- b) Suuruus on vain toinen nopeuden ominaisuuksista. Nopeus muuttuu myös silloin, kun pelkkä suunta muuttuu.
- c) Tehtävässä vauhti on koko ajan sama. Nopeus muuttuu, koska sen suunta kääntyy.
- d) Nopeus on radan tangentin suuntainen. Lisäksi suunta keskipisteeseen kääntyy, kun lapsi liikkuu.

**Vihje:** Mitä kaksi asiaa nopeusvektori kertoo?

**Ratkaisu**
**Kysytty:** miten väite lapsen nopeudesta korjataan
**Periaate:** Nopeus on vektori, jolla on suuruus ja suunta.
**Mallivastaus:** Lapsen vauhti eli nopeuden suuruus pysyy samana, mutta nopeuden suunta on joka hetki radan
tangentin suuntainen. Kun lapsi kiertää ympyrää, tangentin suunta kääntyy, joten nopeus muuttuu.

## fy5-3-L1-14

**Tavoite:** fy5-3-t2 · **Taso:** 1

**Tehtävä:** Pieni kiekko liukuu vaakasuoralla pöydällä kaarevaa reunaa pitkin. Reuna muodostaa kolme neljäsosaa
ympyrästä ja päättyy kohtaan P. Miten kiekko liikkuu heti kohdan P jälkeen, kun kitka jätetään huomiotta?

**Vaihtoehdot:**
a) Suoraan, radan tangentin suuntaan. (oikea)
b) Suoraan poispäin kaaren keskipisteestä.
c) Suoraan kohti kaaren keskipistettä.
d) Kaartaen edelleen samaa ympyrää pitkin.

**Palaute:**
- a) Oikein. Kun reuna ei enää paina kiekkoa, vaakasuoraa voimaa ei ole, ja kiekko jatkaa sen hetkisen nopeutensa suuntaan.
- b) Mikään voima ei työnnä kiekkoa ulospäin. Se jatkaa siihen suuntaan, johon se oli liikkumassa.
- c) Reuna painoi kiekkoa keskipisteeseen päin. Reunan päätyttyä mikään ei enää ohjaa kiekkoa sinne.
- d) Kaartaminen vaatii voimaa kohti keskipistettä. Reunan päätyttyä sellaista voimaa ei ole.

**Vihje:** Mikä vaakasuora voima kiekkoon vaikuttaa kohdan P jälkeen?

**Ratkaisu**
**Kysytty:** kiekon liike kohdan P jälkeen
**Periaate:** Newtonin ensimmäinen laki: kun kokonaisvoima on nolla, kappaleen nopeus ei muutu.
**Mallivastaus:** Reuna painaa kiekkoa vain niin kauan kuin kiekko koskettaa sitä. Kohdan P jälkeen kiekko
jatkaa suoraan radan tangentin suuntaan.

**Kuva:** [kuvat/fy5-3-L1-14.png](kuvat/fy5-3-L1-14.png): pöytä ylhäältä, kaareva reuna (kolme neljäsosaa ympyrästä), päätepiste P ja kiekko. Suuntanuolta ei piirretä.

## fy5-3-L2-09

**Tavoite:** fy5-3-t2 · **Taso:** 2

**Tehtävä:** Polkupyörän takapyörä pyörii nopeasti, ja renkaan ulkoreunasta irtoaa kuraa pyörän ylimmässä kohdassa.
Pyörä on nostettu telineeseen, ja se pyörii myötäpäivään, kun sitä katsotaan kuvan suunnasta. Mihin suuntaan
kurapisara lähtee irtoamishetkellä?

**Vaihtoehdot:**
a) Vaakasuoraan oikealle. (oikea)
b) Suoraan ylöspäin.
c) Vaakasuoraan vasemmalle.
d) Suoraan alaspäin, kohti pyörän akselia.

**Palaute:**
- a) Oikein. Ylimmässä kohdassa renkaan reuna liikkuu vaakasuoraan oikealle, ja pisara jatkaa siihen suuntaan.
- b) Suoraan ylöspäin osoittaa säde poispäin akselista. Pisara ei lennä säteen suuntaan, vaan tangentin suuntaan.
- c) Myötäpäivään pyörivän renkaan yläreuna liikkuu oikealle, ei vasemmalle.
- d) Painovoima vetää pisaraa alaspäin, mutta se muuttaa nopeuden suuntaa vasta vähitellen. Irtoamishetkellä pisaralla on renkaan reunan nopeus, joka on vaakasuora.

**Vihje:** Mihin suuntaan renkaan ylin kohta liikkuu juuri sillä hetkellä?

**Ratkaisu**
**Kysytty:** pisaran liikesuunta irtoamishetkellä
**Periaate:** Irronnut kappale jatkaa aluksi sen hetkisen nopeutensa suuntaan, joka on radan tangentin suunta.
**Mallivastaus:** Myötäpäivään pyörivän renkaan ylin kohta liikkuu oikealle. Pisara lähtee siis vaakasuoraan
oikealle. Sen jälkeen painovoima kaartaa sen rataa alaspäin.

**Kuva:** [kuvat/fy5-3-L2-09.png](kuvat/fy5-3-L2-09.png): pyörä sivulta, kiertosuunta merkitty kaarinuolella, pisara renkaan ylimmässä kohdassa. Suuntanuolta ei piirretä.

## fy5-4-L1-09

**Tavoite:** fy5-4-t1 · **Taso:** 1

**Tehtävä:** Auto ajaa tasaisella vauhdilla liikenneympyrää. Kuvassa auto on kohdassa P, joka on ympyrän
oikeassa reunassa, ja se ajaa sillä hetkellä kohti kuvan yläreunaa. Mihin suuntaan auton normaalikiihtyvyys osoittaa?

**Vaihtoehdot:**
a) Vasemmalle. (oikea)
b) Ylöspäin.
c) Oikealle.
d) Alaspäin.

**Palaute:**
- a) Oikein. Normaalikiihtyvyys osoittaa aina kohti radan keskipistettä.
- b) Liikkeen suuntainen kiihtyvyys muuttaisi vauhtia, mutta vauhti pysyy tässä samana.
- c) Ulospäin ei osoita kiihtyvyys eikä kokonaisvoima. Auton nopeus kääntyy koko ajan kohti keskipistettä.
- d) Liikettä vastaan osoittava kiihtyvyys hidastaisi autoa, mutta vauhti pysyy tässä samana.

**Vihje:** Missä kohdassa ympyrän keskipiste on auton paikalta katsottuna?

**Ratkaisu**
**Kysytty:** normaalikiihtyvyyden suunta kohdassa P
**Periaate:** Tasaisessa ympyräliikkeessä kiihtyvyys osoittaa kohti radan keskipistettä.
**Mallivastaus:** Keskipiste on kohdasta P katsottuna vasemmalla, joten $\overline{a}_\text{n}$ osoittaa vasemmalle.

**Kuva:** [kuvat/fy5-4-L1-09.png](kuvat/fy5-4-L1-09.png): liikenneympyrä ylhäältä, auto kohdassa P ja nopeusnuoli ylöspäin.

## fy5-4-L2-10

**Tavoite:** fy5-4-t1 · **Taso:** 2

**Tehtävä:** Pieni kuula kiertää vaakasuoraa ympyrärataa tasaisella vauhdilla. Radalla on kaksi vastakkaista kohtaa,
A ja B, jotka ovat saman halkaisijan päissä. Miten kuulan normaalikiihtyvyys kohdassa A eroaa
normaalikiihtyvyydestä kohdassa B?

**Vaihtoehdot:**
a) Suuruus on sama, mutta suunta on vastakkainen. (oikea)
b) Kiihtyvyys on sama kummassakin kohdassa, koska vauhti on sama.
c) Suuruus on sama, ja kiihtyvyys osoittaa kummassakin kohdassa kuulan liikkeen suuntaan.
d) Kiihtyvyys on nolla kummassakin kohdassa, koska vauhti ei muutu.

**Palaute:**
- a) Oikein. Suuruus $a_\text{n} = \tfrac{v^2}{r}$ on sama, ja suunta on kummassakin kohdassa kohti keskipistettä eli vastakkainen.
- b) Vektorit ovat samat vain, jos niillä on sama suuruus ja sama suunta. Kohdista A ja B keskipiste on eri suunnissa.
- c) Liikkeen suuntainen kiihtyvyys muuttaisi vauhtia. Normaalikiihtyvyys on kohtisuorassa liikettä vastaan.
- d) Vauhti pysyy samana, mutta nopeuden suunta muuttuu, joten kuula kiihtyy.

**Vihje:** Missä suunnassa radan keskipiste on kummastakin kohdasta katsottuna?

**Ratkaisu**
**Kysytty:** kiihtyvyyksien ero kohdissa A ja B
**Periaate:** Normaalikiihtyvyyden suuruus on $a_\text{n} = \tfrac{v^2}{r}$, ja suunta on kohti radan keskipistettä.
**Mallivastaus:** Koska $v$ ja $r$ ovat samat, kiihtyvyyksien suuruudet ovat yhtä suuret. Keskipiste on A:sta
katsottuna päinvastaisessa suunnassa kuin B:stä, joten kiihtyvyydet osoittavat vastakkaisiin suuntiin.

## fy5-5-L1-10

**Tavoite:** fy5-5-t1 · **Taso:** 1

**Tehtävä:** Kaukana avaruudessa luotain, jonka massa on $500\,\text{kg}$, ohittaa asteroidin, jonka massa on
$5{,}0 \cdot 10^{10}\,\text{kg}$. Opiskelija väittää: ”Asteroidi vetää luotainta suuremmalla voimalla, koska sen
massa on suurempi.” Mikä perustelu on oikein?

**Vaihtoehdot:**
a) Voimat ovat saman vuorovaikutuksen voima ja vastavoima, joten ne ovat yhtä suuret. (oikea)
b) Voimat ovat yhtä suuret, koska ne kumoavat toisensa ja kappaleet ovat tasapainossa.
c) Voimat ovat yhtä suuret, koska luotain ja asteroidi saavat saman kiihtyvyyden.
d) Väite pitää paikkansa, koska suurempi massa aiheuttaa toiseen suuremman voiman.

**Palaute:**
- a) Oikein. Newtonin kolmannen lain mukaan voimat ovat yhtä suuret ja vastakkaissuuntaiset.
- b) Voimat vaikuttavat eri kappaleisiin, joten ne eivät kumoa toisiaan.
- c) Yhtä suuri voima antaa pienemmälle massalle suuremman kiihtyvyyden.
- d) Gravitaatiolaissa on molempien massojen tulo, joten yhtä suuri voima kohdistuu kumpaankin.

**Vihje:** Montako vuorovaikutusta kappaleiden välillä on, ja mitä kolmas laki sanoo vuorovaikutuksesta?

**Ratkaisu**
**Kysytty:** mikä perustelu on oikein
**Periaate:** Newtonin kolmas laki: kun kaksi kappaletta vuorovaikuttaa, kumpaankin kohdistuu yhtä suuri ja vastakkaissuuntainen voima.
**Mallivastaus:** Väite on väärä. Luotain vetää asteroidia yhtä suurella voimalla kuin asteroidi luotainta. Koska
$a = \tfrac{F}{m}$, sama voima antaa luotaimelle $1{,}0 \cdot 10^{8}$ kertaa niin suuren kiihtyvyyden kuin asteroidille.

## fy5-5-L1-11

**Tavoite:** fy5-5-t3 · **Taso:** 1

**Tehtävä:** Kaasupilvessä on tihentymä, jonka massa on $M$, ja sen ulkopuolella kaasuhiukkanen etäisyydellä $r$
tihentymän keskipisteestä. Tihentymään kertyy ainetta, kunnes sen massa on $2M$. Hiukkasen etäisyys ei muutu.
Mitä hiukkaseen kohdistuvalle gravitaatiovoimalle tapahtuu?

**Vaihtoehdot:**
a) Voima kaksinkertaistuu, joten tihentymä kerää ainetta yhä voimakkaammin. (oikea)
b) Voima ei muutu, koska hiukkasen oma massa pysyy samana.
c) Voima puolittuu, koska se jakautuu suuremmalle ainemäärälle.
d) Voima nelinkertaistuu, koska massa vaikuttaa siihen neliöllisesti.

**Palaute:**
- a) Oikein. Gravitaatiovoima on suoraan verrannollinen tihentymän massaan.
- b) Voima riippuu kummankin massasta, ja tihentymän massa kasvaa.
- c) Voima ei jakaannu. Jokainen massan lisäys kasvattaa hiukkaseen kohdistuvaa voimaa.
- d) Neliöllinen riippuvuus koskee etäisyyttä. Massaan voima on suoraan verrannollinen.

**Vihje:** Mistä suureista gravitaatiolaissa voima riippuu?

**Ratkaisu**
**Kysytty:** miten hiukkaseen kohdistuva voima muuttuu
**Periaate:** Gravitaatiolaki $F = G\dfrac{m_1 m_2}{r^2}$: voima on suoraan verrannollinen kumpaankin massaan.
**Mallivastaus:** Etäisyys ja hiukkasen massa pysyvät samoina, ja tihentymän massa kaksinkertaistuu, joten voima
kaksinkertaistuu. Mitä enemmän ainetta tihentymään kertyy, sitä voimakkaammin se vetää lisää ainetta.

## fy5-5-L1-12

**Tavoite:** fy5-5-t3 · **Taso:** 1

**Tehtävä:** Varhainen maailmankaikkeus oli lähes tasainen kaasupilvi, jossa joissakin kohdissa oli hieman
keskimääräistä enemmän ainetta. Mitä näille tihentymille tapahtui gravitaation vaikutuksesta?

**Vaihtoehdot:**
a) Ne vetivät ympäröivää ainetta puoleensa voimakkaammin ja tihenivät entisestään. (oikea)
b) Ne tasoittuivat, koska gravitaatio jakaa aineen aina tasaisesti.
c) Ne pysyivät ennallaan, koska maailmankaikkeus on kokonaisuutena levossa.
d) Ne hajosivat, koska suurempi massa hylkii pienempää.

**Palaute:**
- a) Oikein. Tihentymässä on enemmän massaa, joten sen veto on suurempi, ja siihen kertyy lisää ainetta.
- b) Gravitaatio vetää ainetta yhteen. Epätasaisuus kasvaa eikä tasoitu.
- c) Ympäröivään aineeseen vaikuttaa tihentymän veto, joten se alkaa liikkua.
- d) Gravitaatio on aina vetävä. Massat eivät hylji toisiaan.

**Vihje:** Missä kohdassa gravitaation veto on suurin?

**Ratkaisu**
**Kysytty:** mitä tihentymille tapahtui
**Periaate:** Gravitaatio on sitä suurempi, mitä suuremmat massat vetävät toisiaan.
**Mallivastaus:** Tihentymässä on enemmän ainetta kuin ympärillä, joten se vetää ympäröivää ainetta puoleensa.
Aine kertyy tihentymään, joka kasvaa edelleen.

## fy5-5-L2-11

**Tavoite:** fy5-5-t3 · **Taso:** 2

**Tehtävä:** Missä järjestyksessä tähti syntyy kaasupilvestä?

**Vaihtoehdot:**
a) Tihentymä kasvaa → keskiosa luhistuu → kaasu kuumenee → ydinreaktiot alkavat (oikea)
b) Tihentymä kasvaa → ydinreaktiot alkavat → keskiosa luhistuu → kaasu kuumenee
c) Tihentymä kasvaa → planeetat kasautuvat → planeetat yhtyvät keskellä → ydinreaktiot alkavat
d) Tihentymä laajenee → aine jakautuu tasaisesti → kaasu kuumenee → ydinreaktiot alkavat

**Palaute:**
- a) Oikein. Gravitaatio kerää aineen yhteen, ja luhistuminen kuumentaa kaasun niin kuumaksi, että ydinreaktiot voivat alkaa.
- b) Ydinreaktiot vaativat hyvin kuuman ja tiheän keskustan. Se syntyy vasta, kun gravitaatio on puristanut kaasun kokoon.
- c) Tähti syntyy pilven keskiosan luhistuessa oman painonsa alla, eivätkä planeetat muodosta sitä. Planeetat kasautuvat tähteä ympäröivän kiekon aineesta, ja niiden massa on paljon pienempi kuin tähden.
- d) Gravitaatio puristaa pilveä kokoon. Laajeneva pilvi, jonka aine jakautuu tasaisesti, ei muodosta tähteä.

**Vihje:** Mitä kaasulle pitää tapahtua ennen kuin ydinreaktiot voivat alkaa?

**Ratkaisu**
**Kysytty:** tähden synnyn vaiheiden järjestys
**Periaate:** Gravitaatio tihentää ainetta, ja tiivistyvä kaasu kuumenee.
**Mallivastaus:** Tihentymä kasvaa kaasupilveksi, jonka keskiosa luhistuu oman painonsa alla. Kaasu tiivistyy ja
kuumenee, ja keskustassa käynnistyvät ydinreaktiot: syntyy tähti. Planeetat kasautuvat kehittyvää tähteä
ympäröivän kiekon aineesta.

## fy5-6-L2-10

**Tavoite:** fy5-6-t3 · **Taso:** 2

**Tehtävä:** Kaukaisen tähden ympärillä kiertää kaksi kappaletta. Kappaleen X etäisyys tähdestä vaihtelee välillä
$98\text{–}102\,\text{milj. km}$ ja kappaleen Y etäisyys välillä $40\text{–}360\,\text{milj. km}$. Kumman kappaleen
rataa ympyrämalli kuvaa paremmin, ja miksi?

**Vaihtoehdot:**
a) X:n, koska sen etäisyys tähdestä vaihtelee vain muutaman prosentin keskietäisyydestä. (oikea)
b) Y:n, koska se käy paljon lähempänä tähteä kuin X.
c) Y:n, koska sen etäisyys tähdestä vaihtelee paljon, joten radasta saadaan enemmän mittauksia.
d) Kummankin yhtä hyvin, koska kumpikin kiertää samaa tähteä.

**Palaute:**
- a) Oikein. Ympyrällä etäisyys keskuskappaleesta pysyy vakiona. X:n etäisyys vaihtelee vain $4\,\text{milj. km}$, kun keskietäisyys on $100\,\text{milj. km}$.
- b) Pieni etäisyys ei tee radasta ympyrää. Ratkaisevaa on, kuinka paljon etäisyys vaihtelee.
- c) Suuri vaihtelu tarkoittaa, että rata on pitkänomainen, jolloin ympyrämalli sopii huonosti.
- d) Sama keskuskappale ei kerro radan muotoa. Muoto näkyy siitä, miten etäisyys vaihtelee.

**Vihje:** Vertaa etäisyyden vaihtelua keskietäisyyteen.

**Ratkaisu**
**Kysytty:** kumman kappaleen radalle ympyrämalli sopii
**Periaate:** Ympyräradalla etäisyys keskuskappaleesta pysyy vakiona.
**Mallivastaus:** X:llä vaihtelu on $102 - 98 = 4\,\text{milj. km}$ eli $4\,\%$ keskietäisyydestä $100\,\text{milj. km}$.
Y:llä vaihtelu on $320\,\text{milj. km}$, kun keskietäisyys on $200\,\text{milj. km}$, eli $160\,\%$.
Ympyrämalli sopii siis X:n rataan.

## fy5-7-L2-08

**Tavoite:** fy5-7-t3 · **Taso:** 2

**Tehtävä:** Liiketunnistin mittaa jousen varassa värähtelevän punnuksen poikkeamaa (esimerkkiaineisto). Ajanotto
alkaa, kun punnus ohittaa tasapainoaseman ylöspäin, ja ylöspäin on positiivinen suunta.

| $t$ (s) | $0{,}00$ | $0{,}20$ | $0{,}40$ | $0{,}60$ | $0{,}80$ | $1{,}00$ | $1{,}20$ |
|---|---|---|---|---|---|---|---|
| $x$ (cm) | $0{,}1$ | $2{,}6$ | $2{,}6$ | $0{,}0$ | $-2{,}6$ | $-2{,}6$ | $0{,}1$ |

Mikä sinimalli sopii mittauksiin parhaiten?

**Vaihtoehdot:**
a) $x = 3{,}0\,\text{cm} \cdot \sin\left(\tfrac{2\pi t}{1{,}2\,\text{s}}\right)$ (oikea)
b) $x = 2{,}6\,\text{cm} \cdot \sin\left(\tfrac{2\pi t}{1{,}2\,\text{s}}\right)$
c) $x = 3{,}0\,\text{cm} \cdot \sin\left(\tfrac{2\pi t}{0{,}60\,\text{s}}\right)$
d) $x = 2{,}6\,\text{cm} \cdot \sin\left(\tfrac{2\pi t}{2{,}4\,\text{s}}\right)$

**Palaute:**
- a) Oikein. Jakso on $1{,}2\,\text{s}$, ja hetkellä $0{,}20\,\text{s}$ malli antaa $3{,}0\,\text{cm} \cdot \sin 60^\circ \approx 2{,}6\,\text{cm}$, mikä vastaa mittausta.
- b) Taulukon suurin arvo ei välttämättä ole amplitudi, koska mittaushetki ei osu huippuun. Kokeile mallia hetkellä $0{,}20\,\text{s}$: se antaa vain noin $2{,}3\,\text{cm}$.
- c) Jaksonaika $0{,}60\,\text{s}$ on puolet oikeasta. Hetkellä $0{,}40\,\text{s}$ tämä malli antaa noin $-2{,}6\,\text{cm}$, vaikka mitattu poikkeama on $+2{,}6\,\text{cm}$.
- d) Jakso on $1{,}2\,\text{s}$, koska punnus ohittaa tasapainoaseman ylöspäin uudelleen jo silloin. Hetkellä $0{,}20\,\text{s}$ tämä malli antaisi vain $1{,}3\,\text{cm}$.

**Vihje:** Etsi ensin, milloin punnus ohittaa tasapainoaseman samaan suuntaan. Tarkista sitten amplitudi yhdellä mittauspisteellä.

**Ratkaisu**
**Kysytty:** mittauksiin sopiva sinimalli
**Periaate:** Malli on $x = A \sin\left(\tfrac{2\pi t}{T}\right)$, kun ajanotto alkaa tasapainoaseman ohituksesta ylöspäin.
**Kaava:** $x = A \sin\left(\tfrac{2\pi t}{T}\right) \Rightarrow A = \dfrac{x}{\sin\left(\tfrac{2\pi t}{T}\right)}$
**Sijoitus:** Punnus ohittaa tasapainoaseman ylöspäin hetkillä $0{,}00\,\text{s}$ ja $1{,}20\,\text{s}$, joten $T = 1{,}20\,\text{s}$. Hetkellä $0{,}20\,\text{s}$:
$A = \dfrac{2{,}6\,\text{cm}}{\sin 60^\circ} \approx 3{,}0\,\text{cm}$
**Vastaus:** $x = 3{,}0\,\text{cm} \cdot \sin\left(\tfrac{2\pi t}{1{,}2\,\text{s}}\right)$, kaksi merkitsevää numeroa kuten mittauksissa.
**Järkevyys:** Malli antaa hetkellä $0{,}40\,\text{s}$ arvon $2{,}6\,\text{cm}$ ja hetkellä $0{,}80\,\text{s}$ arvon $-2{,}6\,\text{cm}$, jotka vastaavat mittauksia.

## fy5-9-L1-11

**Tavoite:** fy5-9-t3 · **Taso:** 1

**Tehtävä:** Opiskelija mittaa heilurin $20$ jakson ajan sekuntikellolla ja saa $36{,}0\,\text{s}$. Käsin tehdyn
ajanoton epävarmuus on noin $0{,}2\,\text{s}$. Kuinka suuri on näin määritetyn yhden jakson epävarmuus $\Delta T$?
Anna vastaus sekunteina.

**Vastaus:** $0{,}01\,\text{s}$ (yksikkö s, sallittu poikkeama $5\,\%$)

**Palaute (tavalliset virheet):**
- $0{,}2$: Tämä on koko $20$ jakson ajan epävarmuus. Epävarmuus jaetaan $20$ jaksolle.
- $1{,}8$: Tämä on jaksonaika $T$. Tehtävässä kysytään sen epävarmuutta.
- $4$: Epävarmuus pienenee, kun jaksoja on useampi. Siksi aika jaetaan jaksojen määrällä, ei kerrota sillä.

**Vihje:** Mitä tapahtuu yhden jakson epävarmuudelle, kun $0{,}2\,\text{s}$ jakautuu $20$ jaksolle?

**Ratkaisu**
**Annettu:** $20$ jakson aika $t_{20} = 36{,}0\,\text{s}$, ajanoton epävarmuus $\Delta t = 0{,}2\,\text{s}$
**Kysytty:** yhden jakson epävarmuus $\Delta T$
**Periaate:** Jaksonaika saadaan jakamalla mitattu aika jaksojen määrällä, ja ajanoton epävarmuus jaetaan samalla luvulla.
**Kaava:** $\Delta T = \dfrac{\Delta t}{N}$, missä $N$ on jaksojen määrä
**Muunnokset:** Ei tarvita.
**Sijoitus:** $\Delta T = \dfrac{0{,}2\,\text{s}}{20} = 0{,}01\,\text{s}$
**Vastaus:** $\Delta T \approx 0{,}01\,\text{s}$, yksi merkitsevä numero kuten epävarmuudessa $0{,}2\,\text{s}$. Jaksonaika on siis $T = (1{,}80 \pm 0{,}01)\,\text{s}$.
**Järkevyys:** Yhden jakson mittauksessa epävarmuus olisi noin $0{,}2\,\text{s}$, joten $20$ jakson mittaus on paljon tarkempi.

## fy5-9-L2-10

**Tavoite:** fy5-9-t3 · **Taso:** 2

**Tehtävä:** Opiskelija haluaa mitata heilurin jaksonajan niin, että epävarmuus on enintään $0{,}01\,\text{s}$.
Käsin tehdyn ajanoton epävarmuus on noin $0{,}25\,\text{s}$. Kuinka monta jaksoa hänen on vähintään mitattava
yhdellä kertaa?

**Vastaus:** $25$ (jaksoa, kokonaisluku, sallittu poikkeama $0$)

**Palaute (tavalliset virheet):**
- $24$: Tarkista epävarmuus: $\tfrac{0{,}25\,\text{s}}{24} \approx 0{,}0104\,\text{s}$, mikä ylittää vaaditun $0{,}01\,\text{s}$.
- $0{,}04$: Jaoit väärin päin. Jaksojen määrä saadaan jakamalla ajanoton epävarmuus sallitulla jaksonajan epävarmuudella.
- $250$: Tarkista pilkun paikka: $\tfrac{0{,}25}{0{,}01} = 25$.

**Vihje:** Yhden jakson epävarmuus on ajanoton epävarmuus jaettuna jaksojen määrällä.

**Ratkaisu**
**Annettu:** ajanoton epävarmuus $\Delta t = 0{,}25\,\text{s}$, sallittu jaksonajan epävarmuus $\Delta T_{\text{max}} = 0{,}01\,\text{s}$
**Kysytty:** jaksojen vähimmäismäärä $N$
**Periaate:** Ajanoton epävarmuus jakautuu kaikille mitatuille jaksoille.
**Kaava:** $\Delta T = \dfrac{\Delta t}{N} \le \Delta T_{\text{max}} \Rightarrow N \ge \dfrac{\Delta t}{\Delta T_{\text{max}}}$
**Muunnokset:** Ei tarvita.
**Sijoitus:** $N \ge \dfrac{0{,}25\,\text{s}}{0{,}01\,\text{s}} = 25$
**Vastaus:** Vähintään $25$ jaksoa. Jaksojen määrä on kokonaisluku, ja tulos pyöristetään tarvittaessa ylöspäin, jotta raja ei ylity.
**Järkevyys:** $\tfrac{0{,}25\,\text{s}}{25} = 0{,}01\,\text{s}$.

## fy5-10-L1-11

**Tavoite:** fy5-10-t1 · **Taso:** 1

**Tehtävä:** Järven rannalla näkyy, että aallot tulevat kohti rantaa ja vedessä kelluva lehti nousee ja laskee
paikallaan. Mitä aalto kuljettaa lehden ohi rantaan? Tarkastele ideaalista aaltomallia.

**Vaihtoehdot:**
a) Energiaa, mutta ei vettä. (oikea)
b) Vettä lehden luota rantaan.
c) Vettä ja lehden, jonka se vie mukanaan rantaan.
d) Ei mitään, koska vesi palaa aina takaisin paikalleen.

**Palaute:**
- a) Oikein. Vesi värähtelee paikallaan, mutta häiriö etenee ja kuljettaa energiaa, joka näkyy rannalla esimerkiksi kivien liikkeenä.
- b) Ideaalisessa aaltomallissa väliaineen hiukkaset eivät kulje aallon mukana. Veden kohdat vain värähtelevät.
- c) Lehti nousee ja laskee paikallaan. Jos vesi kulkisi aallon mukana, lehti lähtisi sen kanssa.
- d) Vaikka vesi palaa paikalleen, häiriö etenee, ja sen mukana siirtyy energiaa.

**Vihje:** Vertaa lehden liikettä aallon liikkeeseen.

**Ratkaisu**
**Kysytty:** mitä aalto kuljettaa
**Periaate:** Mekaaninen aalto on häiriön etenemistä väliaineessa. Väliaineen hiukkaset värähtelevät tasapainoasemansa ympärillä.
**Mallivastaus:** Aalto kuljettaa energiaa, ei ainetta. Lehden liike paljastaa, että vesi heilahtelee paikallaan.
Todellisessa veden pinta-aallossa voi lisäksi olla pientä kuljetusta aallon suuntaan.

## fy5-10-L1-12

**Tavoite:** fy5-10-t2 · **Taso:** 1

**Tehtävä:** Missä seuraavista tilanteista aalto on pitkittäinen?

**Vaihtoehdot:**
a) Kaiuttimen ääni etenee ilmassa. (oikea)
b) Näppäillyssä kitaran kielessä etenee aalto.
c) Narun päätä heilautetaan ylös ja alas.
d) Pitkän kierrejousen päätä heilautetaan sivulle.

**Palaute:**
- a) Oikein. Ilman molekyylit värähtelevät äänen etenemissuunnassa, ja tihentymät ja harventumat etenevät.
- b) Kielen kohdat värähtelevät kohtisuoraan kieltä pitkin etenevää aaltoa vastaan, joten aalto on poikittainen.
- c) Naru liikkuu pystysuoraan ja aalto etenee vaakasuoraan, joten aalto on poikittainen.
- d) Sivulle suuntautuva liike on kohtisuorassa etenemissuuntaa vastaan. Sama jousi voisi kuljettaa pitkittäisen aallon, jos päätä työnnettäisiin jousen suunnassa.

**Vihje:** Vertaa väliaineen värähtelyn suuntaa aallon etenemissuuntaan.

**Ratkaisu**
**Kysytty:** missä tilanteessa aalto on pitkittäinen
**Periaate:** Pitkittäisessä aallossa hiukkaset värähtelevät etenemissuunnassa, poikittaisessa kohtisuoraan sitä vastaan.
**Mallivastaus:** Ääni ilmassa on pitkittäinen aalto. Muissa tilanteissa väliaine liikkuu kohtisuoraan aallon
etenemissuuntaa vastaan, joten aalto on poikittainen.

## fy5-10-L2-10

**Tavoite:** fy5-10-t2 · **Taso:** 2

**Tehtävä:** Kynttilä on lähellä kaiutinta, joka toistaa hyvin matalaa ääntä. Liekki huojuu edestakaisin kohti
kaiutinta ja siitä poispäin. Mitä tämä kertoo ääniaallosta?

**Vaihtoehdot:**
a) Ilma värähtelee äänen etenemissuunnassa, joten ääni on pitkittäinen aalto. (oikea)
b) Ilma värähtelee kohtisuoraan etenemissuuntaa vastaan, joten ääni on poikittainen aalto.
c) Ilma virtaa kaiuttimesta poispäin ja kuljettaa äänen mukanaan.
d) Liekki liikkuu, koska kaiutin lämmittää ilmaa.

**Palaute:**
- a) Oikein. Liekki seuraa ilman liikettä, ja liike on kohti kaiutinta ja poispäin eli äänen etenemissuunnassa.
- b) Jos ilma värähtelisi kohtisuoraan etenemissuuntaa vastaan, liekki huojuisi sivulta toiselle.
- c) Liekki huojuu molempiin suuntiin, joten ilma ei virtaa jatkuvasti poispäin. Aalto ei kuljeta ilmaa mukanaan.
- d) Liekin huojunta noudattaa kalvon liikettä. Kyse on ilman värähtelystä, ei lämpenemisestä.

**Vihje:** Missä suunnassa aalto etenee ja missä suunnassa liekki liikkuu?

**Ratkaisu**
**Kysytty:** mitä liekin liike kertoo ääniaallosta
**Periaate:** Aallon laji päätellään siitä, mihin suuntaan väliaine värähtelee etenemissuuntaan nähden.
**Mallivastaus:** Ääni etenee kaiuttimesta poispäin, ja liekki liikkuu samalla suoralla edestakaisin. Ilman
hiukkaset värähtelevät siis etenemissuunnassa, ja ääni on pitkittäinen aalto.

## fy5-12-L1-09

**Tavoite:** fy5-12-t3 · **Taso:** 1 · **Valinnainen** (kuten luvun 12 Fourier-teoria)

**Tehtävä:** Valinnainen: Missä seuraavista Fourier-muunnoksesta on hyötyä?

**Vaihtoehdot:**
a) Selvitetään, miksi piano ja viulu kuulostavat erilaisilta. (oikea)
b) Selvitetään, kuinka kaukana salama iski.
c) Selvitetään, kuinka nopeasti ääni kulkee vedessä.
d) Selvitetään, kuinka kauan kaiku kuuluu hallissa.

**Palaute:**
- a) Oikein. Spektristä näkee, mitä taajuuksia kummankin soittimen äänessä on ja kuinka voimakkaita ne ovat.
- b) Etäisyys saadaan äänen nopeudesta ja viiveestä.
- c) Nopeus saadaan kuljetusta matkasta ja ajasta.
- d) Kaiun kesto saadaan mittaamalla aika, jossa äänitaso laskee, ei taajuuksia erottelemalla.

**Vihje:** Mitä Fourier-muunnos kertoo äänestä?

**Ratkaisu**
**Kysytty:** missä Fourier-muunnosta käytetään
**Periaate:** Fourier-muunnos etsii signaalista siniaaltojen taajuudet ja amplitudit.
**Mallivastaus:** Pianon ja viulun äänen spektrit eroavat, vaikka soittimet soittavat saman sävelen. Spektristä näkee
syyn: taajuuksien voimakkuudet ovat erilaiset.

## fy5-12-L1-10

**Tavoite:** fy5-12-t3 · **Taso:** 1 · **Valinnainen** (kuten luvun 12 Fourier-teoria)

**Tehtävä:** Valinnainen: Ääni soi tasaisena eikä muutu mittauksen aikana. Sen spektrissä on kolme pylvästä: taajuudella
$200\,\text{Hz}$ korkein, taajuudella $400\,\text{Hz}$ sitä matalampi ja taajuudella $600\,\text{Hz}$ matalin. Mikä
seuraavista kuvaa ääntä?

**Vaihtoehdot:**
a) Kolme siniaaltoa soi yhtä aikaa, ja $200\,\text{Hz}$:n aalto on voimakkain. (oikea)
b) Kolme siniaaltoa soi yhtä aikaa, ja $600\,\text{Hz}$:n aalto on voimakkain.
c) Kolme siniaaltoa soi peräkkäin, ja $200\,\text{Hz}$:n aalto soi ensin.
d) Yksi siniaalto soi, ja sen taajuus on $1\,200\,\text{Hz}$.

**Palaute:**
- a) Oikein. Jokainen pylväs on yksi siniaalto, ja pylvään korkeus on sen amplitudi.
- b) $600\,\text{Hz}$:n pylväs on matalin, joten sen amplitudi on pienin.
- c) Tehtävän mukaan ääni ei muutu mittauksen aikana, joten kaikki kolme taajuutta soivat koko ajan yhtä aikaa. Spektri ei itsessään kerro aikajärjestystä.
- d) Spektri näyttää kolme erillistä taajuutta. Niitä ei lasketa yhteen yhdeksi taajuudeksi.

**Vihje:** Mitä pylvään paikka vaaka-akselilla ja pylvään korkeus kertovat?

**Ratkaisu**
**Kysytty:** mitä spektri kertoo äänestä
**Periaate:** Spektrin vaaka-akselilla on taajuus ja pystyakselilla kunkin taajuuden amplitudi.
**Mallivastaus:** Ääni koostuu kolmesta yhtä aikaa soivasta siniaallosta ($200$, $400$ ja $600\,\text{Hz}$). Voimakkain on
$200\,\text{Hz}$:n aalto.

**Kuva:** [kuvat/fy5-12-L1-10.png](kuvat/fy5-12-L1-10.png): pylväsdiagrammi, vaaka-akselilla $f\ (\text{Hz})$, pystyakselilla $A$.

## fy5-12-L2-11

**Tavoite:** fy5-12-t3 · **Taso:** 2 · **Valinnainen** (kuten luvun 12 Fourier-teoria)

**Tehtävä:** Valinnainen: Tehtaan melusta halutaan selvittää, millaiset vaimennuslevyt sopisivat sinne. Miten Fourier-muunnoksesta
on tässä hyötyä?

**Vaihtoehdot:**
a) Spektristä näkee, mitkä taajuudet hallitsevat melua, joten vaimennus voidaan valita niille. (oikea)
b) Spektristä näkee suoraan, kuinka paljon desibelejä levyt vaimentavat.
c) Fourier-muunnos vaimentaa melua, kun tulos soitetaan takaisin huoneeseen.
d) Spektristä näkee, missä kohdassa hallia melun lähde on.

**Palaute:**
- a) Oikein. Vaimennus riippuu taajuudesta, joten ensin selvitetään, mitkä taajuudet melussa ovat voimakkaimmat.
- b) Spektri kertoo melun taajuudet ja niiden amplitudit, ei sitä, miten jokin levy vaikuttaa niihin.
- c) Analysointi ei vaimenna ääntä. Vastamelu on toinen menetelmä, joka tuottaa vastakkaisen aallon.
- d) Yhden kohdan spektri ei kerro lähteen paikkaa.

**Vihje:** Mitä melusta pitää tietää, ennen kuin sopiva vaimennus voidaan valita?

**Ratkaisu**
**Kysytty:** Fourier-muunnoksen hyöty melun torjunnassa
**Periaate:** Spektri näyttää, mitä taajuuksia melussa on ja kuinka voimakkaita ne ovat.
**Mallivastaus:** Mittaamalla melu ja tekemällä sille Fourier-muunnos saadaan selville voimakkaimmat taajuudet,
ja vaimennus voidaan kohdistaa niihin.

## fy5-16-L1-10

**Tavoite:** fy5-16-t3 · **Taso:** 1

**Tehtävä:** Miten dynaaminen mikrofoni muuttaa äänen sähköiseksi signaaliksi?

**Vaihtoehdot:**
a) Äänen paineenvaihtelut liikuttavat kalvoa, ja kalvon mukana liikkuvaan kelaan syntyy magneetin vaikutuksesta vaihtojännite. (oikea)
b) Vaihtovirta kulkee kelassa, ja magneetti liikuttaa kelaa, joka tiivistää ja harventaa ilmaa.
c) Ääni lämmittää kelaa, ja lämpötilan vaihtelu muuttuu jännitteeksi.
d) Kalvo liikuttaa magneettia paikallaan olevan kelan sisään, ja kelaan syntyy tasajännite.

**Palaute:**
- a) Oikein. Jännite vaihtelee samassa tahdissa kuin ääni, joten signaali kuvaa ääntä.
- b) Tämä on kaiuttimen toimintaperiaate. Mikrofoni toimii päinvastoin.
- c) Mikrofonin toiminta perustuu kalvon ja kelan liikkeeseen, ei lämpenemiseen.
- d) Dynaamisessa mikrofonissa kela liikkuu ja magneetti pysyy paikallaan. Jännite vaihtelee äänen tahdissa.

**Vihje:** Mikä osa liikkuu, kun ääni osuu mikrofoniin?

**Ratkaisu**
**Kysytty:** dynaamisen mikrofonin toimintaperiaate
**Periaate:** Kun kela liikkuu magneetin navan ympärillä, siihen syntyy jännite.
**Mallivastaus:** Ääni liikuttaa kalvoa ja kelaa, ja kelaan syntyy vaihtojännite, joka vaihtelee äänen mukana.

## fy5-16-L2-11

**Tavoite:** fy5-16-t3 · **Taso:** 2

**Tehtävä:** Kaiuttimen kelaan kytketään vahvistimen sijasta paristo, ja kytkentä jätetään päälle. Mitä kartiolle tapahtuu?

**Vaihtoehdot:**
a) Se siirtyy yhteen suuntaan ja pysyy siinä, joten jatkuvaa ääntä ei synny. (oikea)
b) Se värähtelee tasaisesti, joten kaiuttimesta kuuluu jatkuva matala ääni.
c) Se ei liiku lainkaan, koska magneetti ei vaikuta pariston virtaan.
d) Se liikkuu edestakaisin yhä nopeammin, joten äänen korkeus nousee.

**Palaute:**
- a) Oikein. Tasavirralla voiman suunta ei vaihdu, joten kartio ei värähtele.
- b) Värähtely vaatii, että voiman suunta vaihtuu. Paristosta tuleva virta kulkee koko ajan samaan suuntaan.
- c) Magneetti vaikuttaa virralliseen kelaan myös silloin, kun virta on tasavirtaa.
- d) Kartio värähtelee samalla taajuudella kuin virta vaihtelee, ja tasavirta ei vaihtele.

**Vihje:** Vaihtuuko paristosta tulevan virran suunta?

**Ratkaisu**
**Kysytty:** kartion liike, kun kelassa kulkee tasavirta
**Periaate:** Magneetti kohdistaa virralliseen kelaan voiman, jonka suunta riippuu virran suunnasta.
**Mallivastaus:** Vahvistimen vaihtovirta vaihtaa voiman suuntaa, ja siksi kartio värähtelee. Pariston virta ei
vaihda suuntaa, joten kartio siirtyy kerran sivuun ja pysyy paikallaan. Kytkettäessä voi kuulua vain napsahdus.
