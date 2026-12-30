## fy9-kokeellisuus-s1

### a)
**Kysytty:** koesuunnitelma kahden kengän pidon vertailuun: mitattavat suureet ja välineet, mittaustapa, vakioitavat asiat ja mittausten määrä
**Periaate:** Pito tarkoittaa lepokitkaa. Lepokitka estää kenkää lähtemästä liukumaan. Lähtökitka eli täysin kehittynyt lepokitka on $\mu_0 N$. Se riippuu siis pinnoista ja siitä, kuinka lujaa kenkä painaa lattiaa. Kengät painavat eri paljon. Siksi vertailuun sopii lepokitkakerroin $\mu_0$, joka kuvaa vain pintoja. Reilussa kokeessa muuttuu vain kenkä.
**Mallivastaus:** *Mitattava suure.* Vertaan kenkien lepokitkakertoimia lattialautaa vasten. Kerroin ei riipu kengän painosta. Siksi voin verrata kenkiä, jotka painavat eri paljon.

*Mittaus (kallistusmenetelmä).* Asetan kengän laudalle. Laitan kengän sisään aina saman punnuksen, esimerkiksi $1\,\text{kg}$. Silloin pohja painuu lautaa vasten kuten pelissä. Nostan laudan toista päätä hitaasti ja tasaisesti, kunnes kenkä alkaa liukua. Juuri sillä hetkellä luen laudan kulman $\alpha_0$ kaltevuusmittarilla.

Kulma voi kasvaa niin suureksi, ettei mittaus onnistu. Silloin käytän vetomenetelmää. Lauta on vaakasuorassa, ja vedän kenkää jousivaa'alla vaakasuoraan. Luen suurimman lukeman juuri ennen kuin kenkä lähtee liikkeelle. Silloin punnitsen kengän ja punnuksen massan keittiövaa'alla.

*Vakiona pidetään* sama lauta ja sen sama kohta, puhdas ja kuiva pinta (pyyhin pölyn ennen jokaista mittausta), sama punnus kengän sisällä, sama kengän asento ja yhtä hidas kallistus tai veto. Huoneen lämpötila ja kosteus pysyvät samoina, kun mittaukset tehdään samana päivänä.

*Toistot.* Mittaan kummallakin kengällä viisi kertaa vuorotellen. Jos pinta muuttuu, muutos vaikuttaa silloin molempiin kenkiin yhtä paljon. Kirjaan jokaisen lukeman taulukkoon.

Valitsen välineen, jonka resoluutio riittää eron havaitsemiseen, ja mainitsen sen: kallistuksessa kaltevuusmittarin resoluutio $0{,}1^\circ$, vedossa jousivaa'an asteikkoväli $0{,}2\,\text{N}$ ja keittiövaa'an resoluutio $1\,\text{g}$.

### b)
**Kysytty:** miten lepokitkakerroin lasketaan mittauksista ja miten kenkien ero osoitetaan
**Periaate:** Rajakulma on kulma, jossa kenkä juuri alkaa liukua. Rajakulmassa lepokitka on suurimmillaan. Se on yhtä suuri kuin painon rinteen suuntainen komponentti eli osa: $\mu_0\, mg\cos\alpha_0 = mg\sin\alpha_0$. Vetomenetelmässä vaakasuoralla laudalla $F = \mu_0 mg$. Toistojen vaihtelu kertoo, kuinka suuri ero voi syntyä pelkästä sattumasta.
**Mallivastaus:** Kallistusmenetelmässä massa supistuu, ja jokaisesta mittauksesta saadaan $\mu_0 = \tan\alpha_0$. Vetomenetelmässä $\mu_0 = \tfrac{F}{mg}$, missä $F$ on jousivaa'an suurin lukema ja $m$ kengän ja punnuksen massa. Lasken kummallekin kengälle viiden tuloksen keskiarvon ja virhearvion vaihteluvälin puolikkaana, esimerkiksi $\mu_0 = 0{,}62 \pm 0{,}03$.

Ero on todennäköisesti todellinen, jos kenkien välit $\bar{\mu}_0 \pm \Delta\mu_0$ eivät mene päällekkäin. Jos välit menevät päällekkäin, ero ei ole suurempi kuin mittausten vaihtelu. Silloin eroa ei voi osoittaa näillä mittauksilla. Se ei kuitenkaan todista, että kengät pitävät yhtä hyvin.

Esimerkki: kulma $\alpha_0 = 25^\circ$ antaa $\mu_0 = \tan 25^\circ \approx 0{,}47$. Lepokitkakerroin on suhdeluku ilman yksikköä.

### c)
**Kysytty:** kaksi merkittävää virhelähdettä ja keinot pienentää niiden vaikutusta
**Periaate:** Nimeä virhelähde niin, että siitä näkee, mitä tapahtuu ja mihin suuntaan tulos muuttuu. Satunnaisvirheen vaikutusta pienennetään toistoilla, systemaattista virhettä mittaustapaa muuttamalla.
**Mallivastaus:** *Liian nopea kallistus tai nykäisevä veto.* Jos lautaa nostetaan nopeasti, kulma ehtii kasvaa ennen kuin luen sen. Silloin tulos on liian suuri. Nykäisy vetomenetelmässä nostaa jousivaa'an lukemaa hetkellisesti. Keino: kallistan tai vedän hitaasti ja tasaisesti ja toistan mittauksen. Mittauksen voi myös kuvata puhelimella. Silloin lukeman hetki näkyy videolta.

*Pinnan muuttuminen.* Pöly, hiekka tai kosteus laudalla tai kengän pohjassa muuttaa kitkaa. Myös pohjan kuluminen mittausten aikana voi muuttaa kitkaa vähitellen. Keino: pyyhin laudan ja pohjat ennen jokaista mittausta ja mittaan kengillä vuorotellen, jotta muutos vaikuttaa kumpaankin samalla tavalla.

Myös jousivaa'an nollakohta tarkistetaan ennen mittausta vaa'an omassa mittausasennossa.

Arvioi virhelähteen suuruuden: jousivaa'an lukemavirhe $0{,}1\,\text{N}$ on $1\,\%$ voimasta $10\,\text{N}$ mutta $5\,\%$ voimasta $2\,\text{N}$. Suurempi voima pienentää siis suhteellista virhettä.

### Yleisiä virheitä
- Pidon mitaksi valitaan pelkkä vetovoima, vaikka kengät painavat eri paljon. Painavampi kenkä vaatii suuremman voiman, vaikka sen pohja ei pitäisi paremmin.
- Suunnitelmasta puuttuu, mitä pidetään vakiona, tai kenkiä mitataan eri laudoilla tai eri päivinä.
- Jokainen kenkä mitataan kerran, jolloin vaihtelua ei näe eikä eroa voi osoittaa.
- Virhelähteeksi kirjoitetaan ”inhimillinen virhe” tai ”mittausvirhe” kertomatta, mikä virhe se on ja miten sitä pienennetään.
- Mitataan liukukitkaa: kenkää vedetään tasaisella nopeudella, vaikka pito tarkoittaa lepokitkaa juuri ennen liukumista.

### Hyväksytään myös
- Kitkakertoimen sijasta voi verrata kenkiä, jos molempiin lisätään punnuksia niin, että kokonaismassa on sama, ja verrataan jousivaa'an lukemia. Massan on silloin oltava sama ja punnittu.

## fy9-kokeellisuus-s2

### a)
**Kysytty:** koesuunnitelma rypsiöljyn ominaislämpökapasiteetin määrittämiseen: mitattavat suureet, mittaustapa ja vakioitavat asiat
**Periaate:** Vastus muuttaa sähköenergiaa sisäenergiaksi teholla $P$. Tämä energia siirtyy lämpönä öljyyn. Kun häviöt ovat pienet, öljyyn siirtyy ajassa $t$ energia $Pt$. Lämpömäärä $Q = cm\,\Delta T$ pätee, kun öljyn olomuoto ei muutu. Öljy ei siis kiehu. Kun mitataan öljyn massa, teho ja lämpötilan muutos ajan funktiona, $c$ voidaan ratkaista.
**Mallivastaus:** *Mittaukset.* Punnitsen ensin tyhjän termospullon ja sitten pullon, jossa on öljyä. Öljyn massa saadaan erotuksesta, esimerkiksi $m = 200{,}0\,\text{g}$. Kirjaan vastuksen tehon $50\,\text{W}$. Asetan vastuksen ja lämpömittarin anturin öljyyn ja suljen kannen. Kirjaan alkulämpötilan, kytken vastuksen ja käynnistän kellon samalla hetkellä. Luen lämpötilan $30\,\text{s}$:n välein. Sekoitan koko ajan, jotta lämpötila on joka kohdassa sama. Kirjaan ajat ja lämpötilat taulukkoon.

*Vakiona pidetään* sama pullo ja kansi, sama sekoitustapa, alkulämpötila lähellä huoneenlämpöä ja lämpötilan nousu enintään noin $20\,{}^\circ\text{C}$, jotta häviöt pysyvät pieninä. Vastus on kokonaan nesteen sisällä.

*Vertailu.* Teen saman mittauksen vedellä, jonka massa on sama. Silloin opettajan väitteen voi testata suoraan. Veden ominaislämpökapasiteetti tunnetaan. Siitä näkee, kuinka paljon astia ja häviöt vaikuttavat tulokseen.

### b)
**Kysytty:** miten ominaislämpökapasiteetti saadaan $(t, T)$-kuvaajasta
**Periaate:** Kun häviöt ovat pienet, $P\,\Delta t = cm\,\Delta T$, joten lämpötila nousee tasaisesti ja $(t, T)$-kuvaaja on suora, jonka kulmakerroin on $k = \tfrac{\Delta T}{\Delta t} = \tfrac{P}{cm}$.
**Mallivastaus:** Piirrän $(t, T)$-kuvaajan: aika vaaka-akselille ja lämpötila pystyakselille. Alussa pisteet ovat suoralla, ja niihin sovitan suoran. Kulmakertoimen luen suoran kahdesta kaukana toisistaan olevasta pisteestä. Sitten $c = \tfrac{P}{mk}$. Esimerkiksi kulmakertoimella $0{,}125\,\text{K/s}$ saataisiin $$
\begin{aligned}
c &= \tfrac{50\,\text{W}}{0{,}200\,\text{kg} \cdot 0{,}125\,\text{K/s}} \\
&= 2{,}0\,\text{kJ/(kg}\cdot\text{K)}
\end{aligned}
$$.

Käytän kuvaajan alkuosaa. Kun öljy lämpenee ympäristöä lämpimämmäksi, lämpöä siirtyy yhä enemmän ympäristöön. Silloin kuvaaja kaartuu ja muuttuu loivemmaksi. Kulmakerroin on parempi kuin pelkkä alkulukema ja loppulukema, koska kaikki pisteet vaikuttavat tulokseen.

### c)
**Annettu:** teho $P = 50\,\text{W}$, massa $m = 200\,\text{g}$, lämpötilan muutos $\Delta T = 20\,{}^\circ\text{C} = 20\,\text{K}$, ominaislämpökapasiteetti $c = 2{,}0\,\text{kJ/(kg}\cdot\text{K)}$; lämpöä ei häviä
**Kysytty:** lämmitysaika $t$ yksikössä $\text{s}$
**Periaate:** Kun lämpöä ei häviä, vastuksen antama energia $Pt$ lämmittää vain öljyä. Öljy ei kiehu eikä muuta olomuotoaan. Siksi lämpömäärä on $Q = cm\,\Delta T$.
**Kaava:** $Pt = cm\,\Delta T$, josta $t = \dfrac{cm\,\Delta T}{P}$
**Muunnokset:** $m = 200\,\text{g} = 200 \cdot 0{,}001\,\text{kg} = 0{,}200\,\text{kg}$ ja $c = 2{,}0\,\text{kJ/(kg}\cdot\text{K)} = 2{,}0 \cdot 1000\,\text{J/(kg}\cdot\text{K)} = 2000\,\text{J/(kg}\cdot\text{K)}$. Lämpötilan muutos on sama celsiusasteina ja kelvineinä.
**Sijoitus:** $t = \dfrac{2000\,\text{J/(kg}\cdot\text{K)} \cdot 0{,}200\,\text{kg} \cdot 20\,\text{K}}{50\,\text{W}} = \dfrac{8000\,\text{J}}{50\,\text{J/s}} = 160\,\text{s}$
**Vastaus:** $t \approx 160\,\text{s}$ eli noin $2{,}7\,\text{min}$. Kaksi merkitsevää numeroa kuten ominaislämpökapasiteetissa $2{,}0\,\text{kJ/(kg}\cdot\text{K)}$ ja tehossa $50\,\text{W}$.
**Järkevyys:** Saman massan vesi tarvitsisi noin kaksi kertaa pidemmän ajan. Syy on se, että veden ominaislämpökapasiteetti $4190\,\text{J/(kg}\cdot\text{K)}$ on noin kaksi kertaa suurempi. Muutaman minuutin mittaus $30\,\text{s}$:n välein antaa kuusi pistettä. Se riittää suoran sovittamiseen.

Tulos on järkevä. Teho $50\,\text{W}$ antaa ajassa $160\,\text{s}$ energian $8{,}0\,\text{kJ}$, ja $0{,}200\,\text{kg} \cdot 2{,}0\,\text{kJ/(kg}\cdot\text{K)} \cdot 20\,\text{K} = 8{,}0\,\text{kJ}$.

### d)
**Kysytty:** tuleeko ominaislämpökapasiteetista lämpöhäviöiden vuoksi liian suuri vai liian pieni, ja miten vaikutusta pienennetään
**Periaate:** Laskussa oletetaan, että koko energia $P\,\Delta t$ lämmittää öljyä. Häviöt ovat systemaattinen virhe, joka vie tulosta aina samaan suuntaan.
**Mallivastaus:** Osa vastuksen energiasta lämmittää termospulloa ja ympäröivää ilmaa. Siksi öljyn lämpötila nousee hitaammin kuin ilman häviöitä. Kulmakerroin $k$ on siksi liian pieni, ja $c = \tfrac{P}{mk}$ tulee **liian suureksi**. Virhe on systemaattinen, joten mittauksen toistaminen ei poista sitä.

Vaikutusta pienennetään näin: kansi pidetään kiinni ja astia eristettynä, mittaus tehdään lyhyellä lämpötila-alueella ja käytetään vain kuvaajan alkuosaa, kuten b-kohdassa.

Toinen tapa on aloittaa muutaman asteen huoneenlämpöä alempaa ja sovittaa suora koko mittaukseen. Silloin öljy saa ympäristöstä alussa suunnilleen yhtä paljon energiaa kuin se menettää lopussa. Lisäksi saman mittauksen voi tehdä vedellä. Veden ominaislämpökapasiteetti tunnetaan. Siksi nähdään, kuinka paljon astia ja häviöt muuttavat tulosta, ja öljyn tulosta voi korjata.

### Yleisiä virheitä
- Lämpötila mitataan vain alussa ja lopussa, jolloin kuvaajaa ei voi piirtää eikä nähdä, missä häviöt alkavat kasvaa.
- Öljyä ja vettä verrataan eri massoilla tai eri astioissa, jolloin vertailu ei ole reilu.
- c-kohdassa massa jätetään grammoiksi tai kilojoulet jouleiksi muuntamatta, jolloin aika tulee tuhatkertaiseksi tai tuhannesosaksi.
- d-kohdassa todetaan, että häviöt ”vääristävät tulosta”, kertomatta suuntaa. Häviöt pienentävät kulmakerrointa, joten $c$ tulee liian suureksi.

### Hyväksytään myös
- b-kohdassa $c$ voi laskea myös kuvaajan kahdesta suoran pisteestä suoraan kaavalla $c = \tfrac{P\,\Delta t}{m\,\Delta T}$, joka on sama asia kuin $c = \tfrac{P}{mk}$.
- a-kohdassa veden mittauksen sijasta voi mitata astian lämpökapasiteetin erikseen tai perustella, että termospullon vaikutus on pieni.

## fy9-kokeellisuus-s3

### a)
**Kysytty:** raportin puutteet ja se, miksi kukin heikentää tulosta tai johtopäätöstä
**Periaate:** Raportti on hyvä, jos toinen ihminen voi toistaa kokeen ja arvioida, kuinka luotettava tulos on. Tulokseen kuuluu aina epävarmuus. Johtopäätös on vain niin vahva kuin aineisto.
**Mallivastaus:** *Ei epävarmuutta ja liikaa numeroita.* Tulos $9{,}6955\,\text{m/s}^2$ esittää viiden numeron tarkkuuden. Ajat kuitenkin vaihtelevat $0{,}07\,\text{s}$, ja tulos on epävarma jo ensimmäisessä desimaalissa. Ilman epävarmuutta tulosta ei voi verrata hypoteesiin.

*Käsin ajoitus.* Reaktioaika, noin $0{,}1\,\text{s}$, on noin $13\,\%$ pudotusajasta $0{,}8\,\text{s}$, ja $g$:n kaavassa aika on toisessa potenssissa. Pudottaja ja ajanottaja ovat eri henkilöt. Siksi kello ei käynnisty täsmälleen sillä hetkellä, kun pallo päästetään irti. Kolme toistoa yhdeltä korkeudelta ei riitä näyttämään hajontaa. Ne eivät myöskään paljasta systemaattista virhettä.

*Ilmanvastus.* Selitys ”ero johtuu ilmanvastuksesta” on perustelematon. Ero taulukkoarvosta on noin $0{,}1\,\text{m/s}^2$, mikä on paljon pienempi kuin ajoituksen epävarmuus (b-kohta). Mittaus ei siis pysty osoittamaan ilmanvastuksen vaikutusta. Ajoitusvirhe voisi yhtä hyvin muuttaa tulosta kumpaan suuntaan tahansa.

*Todistaminen.* Mittaus ei voi todistaa hypoteesia. Se voi vain tukea sitä: taulukkoarvo on epävarmuusvälin sisällä.

*Menetelmän kuvaus.* Raportista puuttuu, mistä mihin korkeus mitattiin (pallon alapinnasta lattiaan) ja millä tarkkuudella, joten koetta ei voi toistaa täsmälleen. Myös tutkimuskysymys on liian yleinen. Se ei kerro menetelmää eikä sitä, mitä kokeella halutaan testata.

### b)
**Annettu:** pudotuskorkeus $h = 3{,}0\,\text{m}$, pudotusajat $0{,}82\,\text{s}$, $0{,}75\,\text{s}$ ja $0{,}79\,\text{s}$; pallo lähtee levosta
**Kysytty:** putoamiskiihtyvyys $g$ ja sen epävarmuus $\Delta g$ yksikössä $\text{m/s}^2$
**Periaate:** Pallo lähtee levosta eli liikkeelle paikaltaan. Lyhyellä pudotuksella ilmanvastus on pieni. Siksi liike on tasaisesti kiihtyvää: $h = \tfrac{1}{2}gt^2$. Paras arvio saadaan aikojen keskiarvosta. Ääriarvomenetelmässä $g$ lasketaan lyhimmällä ja pisimmällä ajalla; lyhin aika antaa suurimman $g$:n.
**Kaava:** $h = \tfrac{1}{2}gt^2$, josta $g = \dfrac{2h}{t^2}$, ja $\Delta g = \dfrac{g_\text{max} - g_\text{min}}{2}$, missä $g_\text{max} = \dfrac{2h}{t_\text{min}^2}$ ja $g_\text{min} = \dfrac{2h}{t_\text{max}^2}$
**Muunnokset:** Ei tarvita, korkeus on metreinä ja ajat sekunteina.
**Sijoitus:** $\bar{t} = \dfrac{0{,}82\,\text{s} + 0{,}75\,\text{s} + 0{,}79\,\text{s}}{3} = 0{,}7867\,\text{s}$ ja $g = \dfrac{2 \cdot 3{,}0\,\text{m}}{(0{,}7867\,\text{s})^2} = 9{,}695\,\text{m/s}^2$. $g_\text{max} = \dfrac{2 \cdot 3{,}0\,\text{m}}{(0{,}75\,\text{s})^2} = 10{,}67\,\text{m/s}^2$, $g_\text{min} = \dfrac{2 \cdot 3{,}0\,\text{m}}{(0{,}82\,\text{s})^2} = 8{,}923\,\text{m/s}^2$ ja $\Delta g = \dfrac{10{,}67\,\text{m/s}^2 - 8{,}923\,\text{m/s}^2}{2} = 0{,}872\,\text{m/s}^2$
**Vastaus:** $g = (9{,}7 \pm 0{,}9)\,\text{m/s}^2$. Virhearvio pyöristetään yhteen merkitsevään numeroon ja tulos samaan desimaaliin.
**Järkevyys:** Taulukkoarvo $9{,}81\,\text{m/s}^2$ on välin $8{,}8\text{–}10{,}6\,\text{m/s}^2$ sisällä. Suhteellinen epävarmuus on noin $9\,\%$. Se sopii siihen, että ajan vaihtelu $\pm 0{,}035\,\text{s}$ on noin $4{,}5\,\%$ ajasta ja toinen potenssi tekee siitä kaksi kertaa suuremman.

Tulos $9{,}7\,\text{m/s}^2$ on epävarmuuden $0{,}9\,\text{m/s}^2$ sisällä arvosta $9{,}81\,\text{m/s}^2$. Mittaus sopii siis yhteen tunnetun arvon kanssa.

### c)
**Kysytty:** parannettu menetelmä ja se, miten tulos lasketaan
**Periaate:** Suurin virhelähde on käsin ajoitus. Se poistuu, kun ajan mittaa laite. Useampi korkeus ja kuvaaja vähentävät yksittäisen mittauksen vaikutusta tulokseen.
**Mallivastaus:** Kuvaan pudotuksen puhelimella pystysuoran mittanauhan edestä. Kamera on pudotusmatkan puolivälin korkeudella. Silloin kuvakulma ei vääristä lukemia. Videolta luen pallon paikan kuva kerrallaan. Kun kuvanopeus on $60\,\text{kuvaa/s}$, kuvien väli on noin $0{,}017\,\text{s}$. Se on paljon vähemmän kuin reaktioaika. Vaihtoehtoisesti käytän kahta valoporttia.

Pudotan pallon esimerkiksi viideltä korkeudelta $0{,}5\text{–}3{,}0\,\text{m}$ ja jokaiselta kolme kertaa. Piirrän $(t^2, h)$-kuvaajan. Mallin $h = \tfrac{1}{2}gt^2$ mukaan se on suora, joka kulkee origon kautta. Suoran kulmakerroin on $\tfrac{g}{2}$, joten $g$ on kaksi kertaa kulmakerroin. Videolta voi myös laskea nopeuden ja piirtää $(t, v)$-kuvaajan, jonka kulmakerroin on $g$. Tennispallon sijasta kannattaa käyttää pientä raskasta palloa, jolloin ilmanvastus on pienempi.

Perustelee parannuksen epävarmuudella: videon kuvaväli, esimerkiksi $\tfrac{1}{30}\,\text{s}$, on selvästi pienempi kuin käsin ajoituksen reaktioaika noin $0{,}1\,\text{s}$.

### Yleisiä virheitä
- Puutteiksi luetellaan vain ”mittausvirheet” tai ”inhimilliset virheet” kertomatta, mikä virhe on kyseessä ja miten se vaikuttaa tulokseen.
- Ilmanvastus hyväksytään selitykseksi, vaikka ero taulukkoarvoon on paljon pienempi kuin mittauksen epävarmuus.
- b-kohdassa $g_\text{max}$ lasketaan pisimmällä ajalla. Aika on nimittäjässä, joten lyhin aika antaa suurimman kiihtyvyyden.
- b-kohdassa $g$ lasketaan kaavalla $g = \tfrac{h}{t^2}$ tai $g = \tfrac{v}{t}$, jolloin unohtuu, että pallo lähtee levosta ja keskinopeus on puolet loppunopeudesta.
- c-kohdassa ehdotetaan vain ”lisää toistoja”. Toistot vaimentavat satunnaisvirhettä, mutta käsin ajoituksen systemaattinen osa jää.

### Hyväksytään myös
- b-kohdassa epävarmuuden voi arvioida myös ajan vaihteluvälin puolikkaasta: $\Delta t = 0{,}035\,\text{s}$ on $4{,}5\,\%$ ajasta, ja $g$:n suhteellinen epävarmuus on noin kaksinkertainen, $9\,\%$ eli noin $0{,}9\,\text{m/s}^2$.
- a-kohdan puutteiksi käyvät myös esimerkiksi se, ettei hypoteesia ole perusteltu, ja se, että tennispallo on kevyt ja iso, joten ilmanvastus on sille suhteellisesti suurempi kuin raskaalle pallolle.

## fy9-kokeellisuus-s4

### a)
**Kysytty:** kuvaaja, josta putoamiskiihtyvyys voidaan määrittää, ja siihen sovitettu suora
**Kuvaaja:** Pienillä heilahduksilla $T = 2\pi\sqrt{\tfrac{l}{g}}$, josta $T^2 = \tfrac{4\pi^2}{g}\, l$. Kun vaaka-akselilla on $l\ (\text{m})$ ja pystyakselilla $T^2\ (\text{s}^2)$, mallin kuvaaja on suora, jonka kulmakerroin on $\tfrac{4\pi^2}{g}$. Jaksonajat ovat $T = t_{10} : 10$: $1{,}055\,\text{s}$, $1{,}304\,\text{s}$, $1{,}523\,\text{s}$, $1{,}706\,\text{s}$, $1{,}881\,\text{s}$ ja $2{,}028\,\text{s}$, ja niiden neliöt $1{,}113\,\text{s}^2$, $1{,}700\,\text{s}^2$, $2{,}320\,\text{s}^2$, $2{,}910\,\text{s}^2$, $3{,}538\,\text{s}^2$ ja $4{,}113\,\text{s}^2$.

<svg data-fig="fy9ko-s4-graph" viewBox="0 0 600 440" role="img" aria-label="Kuvaaja: heilurin jaksonajan neliö T² langan pituuden l funktiona. Kuusi mittauspistettä pituuksilla 0,25–1,00 m on lähes suoralla. Pisteisiin sovitettu suora on jatkettu katkoviivana pystyakselille. Suora leikkaa pystyakselin kohdassa noin 0,10 s² eikä origossa. Suoralle on merkitty kaksi pistettä, joista kulmakerroin luetaan: (0,200 m; 0,91 s²) ja (1,000 m; 4,12 s²). Kulmakerroin on noin 4,01 s²/m." style="max-width:100%;font-size:24px">
  <line x1="154.5" y1="390" x2="154.5" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="229" y1="390" x2="229" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="303.5" y1="390" x2="303.5" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="378" y1="390" x2="378" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="452.5" y1="390" x2="452.5" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="80" y1="319" x2="490" y2="319" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="80" y1="248" x2="490" y2="248" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="80" y1="176.5" x2="490" y2="176.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="80" y1="105.5" x2="490" y2="105.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="79" y1="390" x2="504" y2="390" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M516,390 L503,396 L503,384 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="80" y1="391" x2="80" y2="56" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M80,44 L86,57 L74,57 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="154.5" y1="390" x2="154.5" y2="397" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="132" y="399.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$0{,}2$</div></foreignObject>
  <line x1="229" y1="390" x2="229" y2="397" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="206.5" y="399.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$0{,}4$</div></foreignObject>
  <line x1="303.5" y1="390" x2="303.5" y2="397" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="281" y="399.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$0{,}6$</div></foreignObject>
  <line x1="378" y1="390" x2="378" y2="397" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="355.5" y="399.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$0{,}8$</div></foreignObject>
  <line x1="452.5" y1="390" x2="452.5" y2="397" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="442.5" y="399.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$1$</div></foreignObject>
  <line x1="73" y1="319" x2="80" y2="319" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="48" y="304.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$1$</div></foreignObject>
  <line x1="73" y1="248" x2="80" y2="248" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="48" y="233.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$2$</div></foreignObject>
  <line x1="73" y1="176.5" x2="80" y2="176.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="48" y="162" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$3$</div></foreignObject>
  <line x1="73" y1="105.5" x2="80" y2="105.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="48" y="91" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$4$</div></foreignObject>
  <foreignObject x="50" y="395.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$0$</div></foreignObject>
  <foreignObject x="522" y="375.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$l\ (\text{m})$</div></foreignObject>
  <foreignObject x="70" y="13.5" width="87" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$T^2\ (\text{s}^2)$</div></foreignObject>
  <polyline points="80,382.5 154.5,325.5" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="8 6"/>
  <polyline points="154.5,325.5 475,79.5" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <circle cx="173" cy="311" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="229" cy="269" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="285" cy="225" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="341" cy="183" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="397" cy="138.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="452.5" cy="97.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="154.5" cy="325.5" r="11" fill="none" stroke="#1971c2" stroke-width="2"/>
  <circle cx="452.5" cy="97" r="11" fill="none" stroke="#1971c2" stroke-width="2"/>
  <line x1="154.5" y1="325.5" x2="452.5" y2="325.5" stroke="#1971c2" stroke-width="2" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="452.5" y1="325.5" x2="452.5" y2="97" stroke="#1971c2" stroke-width="2" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <foreignObject x="251" y="291" width="120" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#1971c2">$\Delta l = 0{,}80\,\text{m}$</div></foreignObject>
  <foreignObject x="272.5" y="233.5" width="170" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#1971c2">$\Delta (T^2) = 3{,}21\,\text{s}^2$</div></foreignObject>
  <circle cx="80" cy="382.5" r="7" fill="#c92a2a" stroke="#ffffff" stroke-width="2"/>
  <line x1="88" y1="378.5" x2="186" y2="360" stroke="#c92a2a" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="192" y="345.5" width="120" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#c92a2a">$b \approx 0{,}10\,\text{s}^2$</div></foreignObject>
</svg>

**Mallivastaus:** Pisteet ovat lähes suoralla, joten malli sopii. Suora sovitetaan pisteiden lomaan niin, että pisteitä on sen molemmilla puolilla. Suoraa ei pakoteta origon kautta. Suoran jatke leikkaa pystyakselin kohdassa noin $0{,}10\,\text{s}^2$ eikä origossa. Mallin mukaan jaksonajan pitäisi kuitenkin olla nolla, kun heilurin pituus on nolla. Tämä vakiotermi tulkitaan c-kohdassa.

### b)
**Annettu:** a-kohdan $(l, T^2)$-kuvaaja ja siihen sovitettu suora
**Kysytty:** putoamiskiihtyvyys $g$ yksikössä $\text{m/s}^2$
**Periaate:** Mallin $T^2 = \tfrac{4\pi^2}{g}\, l$ mukaan suoran kulmakerroin on $\tfrac{4\pi^2}{g}$. Pituuden mittauksen vakiovirhe siirtää suoraa, mutta ei muuta kulmakerrointa, joten $g$ saadaan kulmakertoimesta. Lähtökulma $5^\circ$ on niin pieni, että pienen kulman malli pätee.
**Kuvaajan lukeminen:** Suoralta luetaan kaksi kaukana toisistaan olevaa pistettä: $(0{,}200\,\text{m};\ 0{,}91\,\text{s}^2)$ ja $(1{,}000\,\text{m};\ 4{,}12\,\text{s}^2)$.
**Kaava:** $k = \dfrac{\Delta (T^2)}{\Delta l}$ ja $k = \dfrac{4\pi^2}{g}$, josta $g = \dfrac{4\pi^2}{k}$
**Muunnokset:** Ei tarvita: pituus on metreinä ja $T^2$ yksikössä $\text{s}^2$.
**Sijoitus:** $k = \dfrac{4{,}12\,\text{s}^2 - 0{,}91\,\text{s}^2}{1{,}000\,\text{m} - 0{,}200\,\text{m}} = \dfrac{3{,}21\,\text{s}^2}{0{,}800\,\text{m}} = 4{,}013\,\text{s}^2/\text{m}$ ja $g = \dfrac{4\pi^2}{4{,}013\,\text{s}^2/\text{m}} = 9{,}839\,\text{m/s}^2$
**Vastaus:** $g \approx 9{,}8\,\text{m/s}^2$. Kaksi merkitsevää numeroa, koska kulmakerroin luetaan piirretystä suorasta noin $\pm 0{,}1\,\text{s}^2/\text{m}$:n tarkkuudella (d-kohta).
**Järkevyys:** Tulos on lähellä taulukkoarvoa $9{,}81\,\text{m/s}^2$. Tarkistus: metrin heilurin jaksonaika olisi $$
2\pi\sqrt{1{,}0\,\text{m} : 9{,}8\,\text{m/s}^2} \approx 2{,}0\,\text{s}
$$, ja mitattu $T$ on $1{,}000\,\text{m}$:n kohdalla $2{,}03\,\text{s}$, mikä sopii, koska todellinen pituus on hieman mitattua suurempi.

### c)
**Annettu:** a-kohdan suora, b-kohdan kulmakerroin $k = 4{,}013\,\text{s}^2/\text{m}$; pituus mitattiin kuulan yläpintaan
**Kysytty:** vakiotermin syy ja kuulan halkaisija $d$ senttimetreinä
**Periaate:** Heilurin pituus on kiinnityskohdasta punnuksen keskipisteeseen. Mitatusta pituudesta $l$ puuttuu joka kerta kuulan säde $r$. Siksi todellinen pituus on $l + r$, ja malli on $T^2 = \tfrac{4\pi^2}{g}(l + r) = kl + kr$. Vakiotermi on siis $b = kr$, ja se on sama systemaattinen virhe jokaisessa pisteessä.
**Kuvaajan lukeminen:** Suoran katkoviivajatke leikkaa pystyakselin kohdassa $b \approx 0{,}10\,\text{s}^2$.
**Kaava:** $b = kr$, josta $r = \dfrac{b}{k}$ ja $d = 2r = \dfrac{2b}{k}$
**Muunnokset:** $r$ saadaan metreinä, ja $1\,\text{m} = 100\,\text{cm}$.
**Sijoitus:** $r = \dfrac{0{,}10\,\text{s}^2}{4{,}013\,\text{s}^2/\text{m}} = 0{,}0249\,\text{m} = 0{,}0249 \cdot 100\,\text{cm} = 2{,}49\,\text{cm}$ ja $d = 2 \cdot 2{,}49\,\text{cm} = 4{,}98\,\text{cm}$
**Vastaus:** $d \approx 5\,\text{cm}$, yksi tai kaksi merkitsevää numeroa, koska vakiotermi luetaan kuvaajalta vain noin $\pm 0{,}02\,\text{s}^2$:n tarkkuudella, mikä muuttaa halkaisijaa noin $\pm 1\,\text{cm}$.
**Järkevyys:** Teräskuula, jonka halkaisija on muutama senttimetri, on tavallinen heilurin punnus. Suoran jatke leikkaa vaaka-akselin kohdassa $l = -r \approx -2{,}5\,\text{cm}$: siinä todellinen pituus olisi nolla.

### d)
**Kysytty:** miten pituuden systemaattinen virhe vaikutti b-kohdan tulokseen ja rivikohtaiseen laskuun, ja onko tulos sopusoinnussa arvon $9{,}81\,\text{m/s}^2$ kanssa
**Periaate:** Vakiovirhe, joka on jokaisessa pisteessä sama, siirtää suoraa mutta ei muuta sen kulmakerrointa. Rivikohtaisessa laskussa sama virhe menee suoraan jokaiseen tulokseen.
**Mallivastaus:** *Kulmakerroin.* Jokaisesta pituudesta puuttuu sama $2{,}5\,\text{cm}$. Siksi koko suora siirtyy, mutta sen jyrkkyys ei muutu. b-kohdan $g$ ei siis muutu vääräksi, ja virhe näkyy vakioterminä.

*Rivikohtainen lasku.* Jos $g = \tfrac{4\pi^2 l}{T^2}$ laskettaisiin jokaiselta riviltä mitatulla pituudella, jokainen tulos olisi liian pieni, koska $l$ on liian pieni. Virhe olisi suurin lyhyellä langalla, jossa $2{,}5\,\text{cm}$ on suurin osa pituudesta: $l = 0{,}250\,\text{m}$ antaa $8{,}9\,\text{m/s}^2$ ja $l = 1{,}000\,\text{m}$ antaa $9{,}6\,\text{m/s}^2$. Keskiarvo ei korjaisi virhettä.

*Sopusointu.* Suoraa voi kiertää hieman niin, että se kulkee yhä pisteiden epävarmuuksien sisällä. Silloin kulmakerroin voi muuttua noin $\pm 0{,}1\,\text{s}^2/\text{m}$. Arvoilla $3{,}91$ ja $4{,}11\,\text{s}^2/\text{m}$ saadaan $g = 10{,}1$ ja $9{,}6\,\text{m/s}^2$, joten $g = (9{,}8 \pm 0{,}3)\,\text{m/s}^2$. Taulukkoarvo $9{,}81\,\text{m/s}^2$ on välin sisällä, joten mittaus on sopusoinnussa sen kanssa.

### Yleisiä virheitä
- Kuvaajaksi piirretään $(l, T)$, jonka pisteet ovat kaarevalla käyrällä, ja siihen sovitetaan suora.
- $T^2$ lasketaan kymmenen heilahduksen ajasta jakamatta ensin kymmenellä.
- Suora pakotetaan kulkemaan origon kautta, jolloin kulmakerroin muuttuu ja vakiotermin tieto katoaa.
- Kulmakerrointa pidetään sellaisenaan kiihtyvyytenä $g$, tai $g = \tfrac{k}{4\pi^2}$.
- c-kohdassa vakiotermiä pidetään mittausvirheenä, jota ei voi selittää, tai sen syyksi arvataan ilmanvastus, joka ei siirtäisi suoraa vakiomäärällä.

### Hyväksytään myös
- b-kohdassa kulmakertoimen saa myös laskimen tai taulukkolaskennan suoran sovituksesta ($k = 4{,}02\,\text{s}^2/\text{m}$, $g = 9{,}82\,\text{m/s}^2$) tai muista kaukana toisistaan olevista suoran pisteistä. Kulmakertoimet $3{,}9\text{–}4{,}1\,\text{s}^2/\text{m}$ eli $g = 9{,}6\text{–}10{,}1\,\text{m/s}^2$ hyväksytään.
- c-kohdassa vakiotermi $0{,}08\text{–}0{,}12\,\text{s}^2$ ja halkaisija $4\text{–}6\,\text{cm}$ hyväksytään, samoin säde $r$ suoran ja vaaka-akselin leikkauskohdasta.

## fy9-kokeellisuus-s5

### a)
**Annettu:** kiven massa $m = 187{,}4\,\text{g}$, vedenpinnan lukemat $V_1 = 120\,\text{m}\textsf{l}$ ja $V_2 = 190\,\text{m}\textsf{l}$
**Kysytty:** kiven tiheys $\rho$ yksikössä $\text{kg/m}^3$
**Periaate:** Kun kivi upotetaan veteen, se syrjäyttää eli työntää pois tieltään oman tilavuutensa verran vettä. Siksi kiven tilavuus on yhtä suuri kuin vedenpinnan nousu. Tiheys on massa jaettuna tilavuudella.
**Kaava:** $V = V_2 - V_1$ ja $\rho = \dfrac{m}{V} = \dfrac{m}{V_2 - V_1}$
**Muunnokset:** $1\,\text{m}\textsf{l} = 1\,\text{cm}^3$ ja $1\,\text{g/cm}^3 = 1000\,\text{kg/m}^3$.
**Sijoitus:** $V = 190\,\text{cm}^3 - 120\,\text{cm}^3 = 70\,\text{cm}^3$ ja $\rho = \dfrac{187{,}4\,\text{g}}{70\,\text{cm}^3} = 2{,}677\,\text{g/cm}^3 = 2{,}677 \cdot 1000\,\text{kg/m}^3 = 2677\,\text{kg/m}^3$
**Vastaus:** $\rho \approx 2{,}7 \cdot 10^{3}\,\text{kg/m}^3$ (laskettu $2677\,\text{kg/m}^3$). Tuloksessa on kaksi merkitsevää numeroa, koska tilavuus $70\,\text{cm}^3$ on lukemien erotus ja kahden numeron luku. Kun epävarmuus lasketaan (b-kohta), tulos kirjoitetaan epävarmuuden desimaaliin: $(2680 \pm 80)\,\text{kg/m}^3$.
**Järkevyys:** Tiheys on noin $2{,}7$-kertainen veden tiheyteen nähden, mikä on tavallisille kivilajeille tyypillistä: kivi uppoaa, ja kämmenen kokoinen kivi painaa satoja grammoja.

Tiheys $2{,}7\,\text{g/cm}^3$ on suurempi kuin veden $1{,}0\,\text{g/cm}^3$. Se sopii siihen, että kivi uppoaa, ja on kiven tyypillinen arvo.

### b)
**Annettu:** $m = (187{,}4 \pm 0{,}1)\,\text{g}$; lukemat $120\,\text{m}\textsf{l}$ ja $190\,\text{m}\textsf{l}$, kummankin epävarmuus puolet asteikkovälistä $2\,\text{m}\textsf{l}$ eli $1\,\text{m}\textsf{l}$
**Kysytty:** tiheyden epävarmuus $\Delta\rho$ yksikössä $\text{kg/m}^3$
**Periaate:** Tilavuus on kahden lukeman erotus. Kumpikin lukema voi olla väärin enintään arvioidun epävarmuuden verran. Siksi erotuksen epävarmuus on epävarmuuksien summa. Ääriarvomenetelmässä suurin tiheys saadaan suurimmalla massalla ja pienimmällä tilavuudella, pienin päinvastoin.
**Kaava:** $\Delta V = \Delta V_1 + \Delta V_2$, $\rho_\text{max} = \dfrac{m + \Delta m}{V - \Delta V}$, $\rho_\text{min} = \dfrac{m - \Delta m}{V + \Delta V}$ ja $\Delta\rho = \dfrac{\rho_\text{max} - \rho_\text{min}}{2}$
**Muunnokset:** $1\,\text{m}\textsf{l} = 1\,\text{cm}^3$ ja $1\,\text{g/cm}^3 = 1000\,\text{kg/m}^3$.
**Sijoitus:** $\Delta V = 1\,\text{cm}^3 + 1\,\text{cm}^3 = 2\,\text{cm}^3$, $\rho_\text{max} = \dfrac{187{,}5\,\text{g}}{68\,\text{cm}^3} = 2{,}757\,\text{g/cm}^3$, $\rho_\text{min} = \dfrac{187{,}3\,\text{g}}{72\,\text{cm}^3} = 2{,}601\,\text{g/cm}^3$ ja $\Delta\rho = \dfrac{2{,}757\,\text{g/cm}^3 - 2{,}601\,\text{g/cm}^3}{2} = 0{,}078\,\text{g/cm}^3 = 78\,\text{kg/m}^3$
**Vastaus:** $\Delta\rho \approx 80\,\text{kg/m}^3$, yksi merkitsevä numero, joten $\rho = (2680 \pm 80)\,\text{kg/m}^3$.
**Järkevyys:** Suhteellinen epävarmuus $80 : 2680 \approx 3\,\%$ on lähes sama kuin tilavuuden suhteellinen epävarmuus $2 : 70 \approx 2{,}9\,\%$, koska massan epävarmuus on hyvin pieni.

Suhteellinen epävarmuus on $\tfrac{80}{2680} \approx 3\,\%$.

### c)
**Kysytty:** voiko kiven tunnistaa graniitiksi tai basaltiksi tiheyden perusteella
**Periaate:** Tulosta verrataan taulukon alueisiin epävarmuus huomioon ottaen. Jos epävarmuusväli osuu vain yhden kivilajin alueelle, tulos tukee sitä.
**Mallivastaus:** Kiven tiheys on todennäköisesti välillä $2600\text{–}2760\,\text{kg/m}^3$. Väli on kokonaan graniitin tyypillisellä alueella $2600\text{–}2800\,\text{kg/m}^3$, ja basaltin alaraja $2800\,\text{kg/m}^3$ on välin ulkopuolella. Tulos tukee siis graniittia, ja basaltti on epätodennäköinen.

Tiheys yksin ei kuitenkaan todista kivilajia. Taulukon arvot ovat tyypillisiä arvoja eivätkä tarkkoja rajoja. Monella muullakin kivilajilla on tiheys $2{,}6\text{–}2{,}8\,\text{g/cm}^3$. Varmuuden saa vasta, kun tiheyden lisäksi tutkitaan esimerkiksi kiven väriä, rakeita ja kovuutta.

Suhteellinen epävarmuus on $\tfrac{80}{2680} \approx 3\,\%$. Tulosvälin yläraja $2760\,\text{kg/m}^3$ on vain $40\,\text{kg/m}^3$ basaltin alarajan alapuolella. Jos epävarmuus olisi yli $120\,\text{kg/m}^3$ (noin $4{,}5\,\%$), väli ulottuisi myös basaltin alueelle.

### d)
**Kysytty:** kumpi mittaus rajoittaa tarkkuutta enemmän ja miten tulosta tarkennetaan
**Periaate:** Suhteelliset epävarmuudet kertovat, mikä mittaus vaikuttaa tulokseen eniten. Tarkkuutta kannattaa parantaa siinä mittauksessa, jonka suhteellinen epävarmuus on suurin.
**Mallivastaus:** Massan suhteellinen epävarmuus on $0{,}1\,\text{g} : 187{,}4\,\text{g} \approx 0{,}05\,\%$ ja tilavuuden $2\,\text{cm}^3 : 70\,\text{cm}^3 \approx 3\,\%$. Tilavuuden suhteellinen epävarmuus on siis noin 50-kertainen massan epävarmuuteen verrattuna, eikä tarkempi vaaka auttaisi.

Tilavuuden epävarmuutta pienennetään kapeammalla mittalasilla, jonka asteikkoväli on esimerkiksi $1\,\text{m}\textsf{l}$ tai pienempi, jos kivi mahtuu siihen.

Toinen tapa on ylivuotoastia. Kivi upotetaan täyteen astiaan. Vesi, joka valuu yli, kerätään ja punnitaan. Silloin $V = \tfrac{m_\text{vesi}}{\rho_\text{vesi}}$. Punnituksen epävarmuus on vain $0{,}1\,\text{g}$. Ylivuotoputkeen ja astian seinämiin jää kuitenkin vettä, ja se tuo suuremman epävarmuuden, noin $0{,}5\,\text{cm}^3$. Siksi tapa on mittalasia tarkempi vain, jos se tehdään huolellisesti. Kiven pinnalta poistetaan ilmakuplat, jotka muuten kasvattaisivat tilavuutta.

### Yleisiä virheitä
- Kiven tilavuudeksi otetaan loppulukema $190\,\text{m}\textsf{l}$ eikä vedenpinnan nousua.
- Tilavuuden epävarmuudeksi otetaan vain yhden lukeman $1\,\text{m}\textsf{l}$, vaikka tilavuus on kahden lukeman erotus.
- Ääriarvoissa yhdistetään suurin massa ja suurin tilavuus, jolloin tiheyden vaihteluväli jää liian pieneksi.
- Yksiköt muunnetaan väärin: $1\,\text{g/cm}^3$ on $1000\,\text{kg/m}^3$, ei $1\,\text{kg/m}^3$ eikä $100\,\text{kg/m}^3$.
- c-kohdassa kivilaji ”todistetaan” tiheydestä, tai epävarmuusväli jätetään vertailusta pois.

### Hyväksytään myös
- a-kohdan vastaukseksi $2{,}7 \cdot 10^3\,\text{kg/m}^3$ tai $2{,}68\,\text{g/cm}^3$, kun yksikkö on oikein.
- b-kohdassa epävarmuuden voi laskea myös suhteellisista epävarmuuksista: $$
\begin{aligned}
\tfrac{\Delta\rho}{\rho} &\approx 0{,}05\,\% + 2{,}9\,\% \\
&\approx 2{,}9\,\%
\end{aligned}
$$, jolloin $\Delta\rho \approx 80\,\text{kg/m}^3$.

## fy9-kokeellisuus-s6

### a)
**Kysytty:** mitä vakiohidastuvuus ennustaa jarrutusmatkan ja nopeuden yhteydestä ja millaisella kuvaajalla oletuksen voi testata
**Periaate:** Kun hidastuvuus $a$ on vakio, liike on tasaisesti muuttuvaa. Silloin pysähtymiseen asti pätee $0 = v^2 - 2as$, kuten jarrutusmatkan laskussa.
**Mallivastaus:** Vakiohidastuvuudella jarrutusmatka on $s = \tfrac{v^2}{2a}$, eli matka on suoraan verrannollinen nopeuden neliöön. Kun nopeus on kaksi kertaa suurempi, matka on neljä kertaa pidempi. Taulukossa matka on $1{,}0\,\text{m}$ nopeudella $10\,\text{km/h}$ ja $3{,}8\,\text{m}$ nopeudella $20\,\text{km/h}$. Se on lähellä neljää kertaa enemmän.

Oletuksen voi testata piirtämällä $(v^2, s)$-kuvaajan. Jos oletus pitää, pisteet ovat origon kautta kulkevalla suoralla, jonka kulmakerroin on $\tfrac{1}{2a}$. $(v, s)$-kuvaaja ei sovi testiin. Sen pisteet olisivat paraabelilla, ja paraabelia on vaikea erottaa muista kaarevista käyristä.

### b)
**Kysytty:** oletusta testaava kuvaaja ja siitä määritetty hidastuvuus
**Kuvaaja:** Nopeudet muunnetaan ensin yksikköön $\text{m/s}$ jakamalla luvulla $3{,}6$ ja korotetaan sitten toiseen potenssiin: $10\,\text{km/h} = 2{,}78\,\text{m/s}$, joten $v^2 = 7{,}7\,\text{m}^2/\text{s}^2$, ja samoin $17{,}4$, $30{,}9$, $48{,}2$ ja $69{,}4\,\text{m}^2/\text{s}^2$. Vaaka-akselilla on $v^2\ (\text{m}^2/\text{s}^2)$ ja pystyakselilla $s\ (\text{m})$.

<svg data-fig="fy9ko-s6-graph" viewBox="0 0 600 430" role="img" aria-label="Kuvaaja: polkupyörän jarrutusmatka s nopeuden neliön v² funktiona. Nopeus on muutettu yksikköön metriä sekunnissa. Viisi mittauspistettä nopeuden neliöillä 7,7–69,4 m²/s² on lähellä suoraa, joka kulkee origon kautta. Suoralta on luettu piste (60 m²/s²; 7,2 m). Siksi kulmakerroin on 0,12 s²/m." style="max-width:100%;font-size:24px">
  <line x1="124" y1="380" x2="124" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="167.5" y1="380" x2="167.5" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="211" y1="380" x2="211" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="255" y1="380" x2="255" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="299" y1="380" x2="299" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="342.5" y1="380" x2="342.5" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="386" y1="380" x2="386" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="430" y1="380" x2="430" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="80" y1="318" x2="430" y2="318" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="80" y1="256" x2="430" y2="256" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="80" y1="194" x2="430" y2="194" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="80" y1="132" x2="430" y2="132" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="80" y1="70" x2="430" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="79" y1="380" x2="444" y2="380" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M456,380 L443,386 L443,374 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="80" y1="381" x2="80" y2="56" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M80,44 L86,57 L74,57 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="124" y1="380" x2="124" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="167.5" y1="380" x2="167.5" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="151" y="389.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$20$</div></foreignObject>
  <line x1="211" y1="380" x2="211" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="255" y1="380" x2="255" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="238.5" y="389.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$40$</div></foreignObject>
  <line x1="299" y1="380" x2="299" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="342.5" y1="380" x2="342.5" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="326" y="389.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$60$</div></foreignObject>
  <line x1="386" y1="380" x2="386" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="430" y1="380" x2="430" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="413.5" y="389.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$80$</div></foreignObject>
  <line x1="73" y1="318" x2="80" y2="318" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="48" y="303.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$2$</div></foreignObject>
  <line x1="73" y1="256" x2="80" y2="256" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="48" y="241.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$4$</div></foreignObject>
  <line x1="73" y1="194" x2="80" y2="194" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="48" y="179.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$6$</div></foreignObject>
  <line x1="73" y1="132" x2="80" y2="132" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="48" y="117.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$8$</div></foreignObject>
  <line x1="73" y1="70" x2="80" y2="70" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="35" y="55.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$10$</div></foreignObject>
  <foreignObject x="50" y="385.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$0$</div></foreignObject>
  <foreignObject x="462" y="365.5" width="124" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$v^2\ (\text{m}^2/\text{s}^2)$</div></foreignObject>
  <foreignObject x="70" y="13.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$s\ (\text{m})$</div></foreignObject>
  <polyline points="80,380 114,351" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="8 6"/>
  <polyline points="114,351 384,120.5" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <polyline points="384,120.5 417,92" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="8 6"/>
  <circle cx="114" cy="349" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="156" cy="318" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="215" cy="262" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="291" cy="206.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="384" cy="116.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <line x1="342.5" y1="157" x2="342.5" y2="380" stroke="#1971c2" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="80" y1="157" x2="342.5" y2="157" stroke="#1971c2" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <circle cx="342.5" cy="157" r="9" fill="none" stroke="#1971c2" stroke-width="2"/>
  <foreignObject x="356.5" y="168.5" width="174" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$(60\,\tfrac{\text{m}^2}{\text{s}^2};\ 7{,}2\,\text{m})$</span></div></foreignObject>
  <foreignObject x="97.5" y="80.5" width="308" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$k = \tfrac{7{,}2\,\text{m}}{60\,\text{m}^2/\text{s}^2} = 0{,}12\,\tfrac{\text{s}^2}{\text{m}}$</span></div></foreignObject>
</svg>

**Mallivastaus:** Pisteet ovat lähellä origon kautta kulkevaa suoraa, joten vakiohidastuvuuden oletus saa tukea. Suora sovitetaan pisteisiin, ja se kulkee origon kautta mittaustarkkuuden rajoissa, kuten malli ennustaa. Suoralta luetaan kaukana origosta oleva piste $(60\,\text{m}^2/\text{s}^2;\ 7{,}2\,\text{m})$, joten kulmakerroin on $k = \tfrac{7{,}2\,\text{m}}{60\,\text{m}^2/\text{s}^2} = 0{,}12\,\text{s}^2/\text{m}$. Koska $s = \tfrac{1}{2a}\, v^2$, kulmakerroin on $k = \tfrac{1}{2a}$ ja hidastuvuus

$$
\begin{aligned}
a &= \tfrac{1}{2k} \\
&= \tfrac{1}{2 \cdot 0{,}12\,\text{s}^2/\text{m}} \\
&= 4{,}167\,\text{m/s}^2 \\
&\approx 4{,}2\,\text{m/s}^2
\end{aligned}
$$,

kaksi merkitsevää numeroa kuten jarrutusmatkoissa ja kulmakertoimessa.

### c)
**Annettu:** hidastuvuus $a = 4{,}1667\,\text{m/s}^2$ (b-kohta), vaakasuora tie, pyörät eivät lukkiudu, $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** pienin lepokitkakerroin $\mu_0$ renkaiden ja asfaltin välillä
**Periaate:** Ilmanvastus jätetään pois. Silloin pyörää ja pyöräilijää hidastaa vaakasuunnassa vain tien kitkavoima renkaisiin. Renkaat eivät luista asfalttia vasten. Siksi kyse on lepokitkasta, joka voi olla enintään $\mu_0 N$. Tie on vaakasuora, joten pystysuunnassa $N = mg$. Newtonin toisen lain mukaan kitkavoiman on oltava $ma$.
**Kaava:** Positiivinen suunta on hidastuvuuden suunta, liikettä vastaan. Vaakasuunnassa $\Sigma F_x = F_{\mu 0} = ma$ ja pystysuunnassa $\Sigma F_y = N - mg = 0$, joten $N = mg$. Lepokitkalle $F_{\mu 0} \le \mu_0 N$, joten $ma \le \mu_0 mg$. Massa supistuu, joten $\mu_0 \ge \dfrac{a}{g}$
**Muunnokset:** Ei tarvita, kiihtyvyydet ovat yksikössä $\text{m/s}^2$.
**Sijoitus:** $\mu_0 \ge \dfrac{4{,}1667\,\text{m/s}^2}{9{,}81\,\text{m/s}^2} = 0{,}4247$
**Vastaus:** $\mu_0 \ge 0{,}43$. Kaksi merkitsevää numeroa kuten hidastuvuudessa $4{,}2\,\text{m/s}^2$. Alaraja pyöristetään ylöspäin, koska pienempi arvo ($0{,}42$) ei riittäisi. Kitkakertoimella ei ole yksikköä.
**Järkevyys:** Kuivan asfaltin ja kumin lepokitkakerroin on yleensä selvästi suurempi, noin $0{,}7\text{–}0{,}9$. Siksi jarrutus on mahdollinen niin, että pyörät eivät lukkiudu. Hidastuvuus $4{,}2\,\text{m/s}^2$ on vähän alle puolet putoamiskiihtyvyydestä. Se sopii polkupyörän jarrutukseen.

### d)
**Annettu:** sovelluksen nopeus on $5\,\%$ todellista suurempi kaikissa ajoissa: $v_\text{sovellus} = 1{,}05\, v$; b-kohdan hidastuvuus $4{,}1667\,\text{m/s}^2$
**Kysytty:** kuinka monta prosenttia ja mihin suuntaan b-kohdan hidastuvuus poikkeaa todellisesta, ja muuttuuko johtopäätös
**Periaate:** Virhe on systemaattinen: jokainen nopeus on kerrottu samalla luvulla. Kuvaajassa jokainen $v^2$ on siksi kerrottu luvulla $1{,}05^2$, ja suoran kulmakerroin $k = \tfrac{s}{v^2}$ on samassa suhteessa liian pieni. Hidastuvuus on $a = \tfrac{1}{2k}$, joten se on samassa suhteessa liian suuri.
**Kaava:** $v_\text{sovellus}^2 = 1{,}05^2\, v^2$, joten $k_\text{sovellus} = \dfrac{k}{1{,}05^2}$ ja $a_\text{sovellus} = 1{,}05^2\, a$; poikkeama on $\dfrac{a_\text{sovellus} - a}{a} = 1{,}05^2 - 1$
**Muunnokset:** Prosentti desimaalilukuna: $5\,\% = 0{,}05$.
**Sijoitus:** $1{,}05^2 - 1 = 1{,}1025 - 1 = 0{,}1025 = 10{,}25\,\%$ ja todellinen hidastuvuus $a = \dfrac{4{,}1667\,\text{m/s}^2}{1{,}1025} = 3{,}779\,\text{m/s}^2$
**Vastaus:** b-kohdan hidastuvuus on noin $10\,\%$ liian suuri; todellinen hidastuvuus on noin $3{,}8\,\text{m/s}^2$. Tulos ilmoitetaan noin-arvona, koska hidastuvuus $4{,}2\,\text{m/s}^2$ tunnetaan kahden numeron tarkkuudella. Johtopäätös vakiohidastuvuudesta ei muutu. Jokainen $v^2$ muuttuu samassa suhteessa. Siksi pisteet ovat yhä suoralla, joka kulkee origon kautta. Vain suoran kulmakerroin muuttuu.
**Järkevyys:** Nopeus on kaavassa toisessa potenssissa. Siksi pieni suhteellinen virhe tulee kaksi kertaa suuremmaksi: $2 \cdot 5\,\% = 10\,\%$. Myös c-kohdan pienin kitkakerroin pienenee samassa suhteessa noin $0{,}39$:ään.

### Yleisiä virheitä
- Kuvaajaksi piirretään $(v, s)$, ja kaarevaan pisteistöön sovitetaan suora.
- Nopeudet neliöidään yksikössä $\text{km/h}$, jolloin hidastuvuus tulee väärään yksikköön ja väärän suuruiseksi; muunnos on $1\,\text{m/s} = 3{,}6\,\text{km/h}$.
- Hidastuvuudeksi otetaan kulmakerroin itse tai $\tfrac{1}{k}$; kertoimesta $\tfrac{1}{2}$ unohtuu kakkonen.
- c-kohdassa käytetään liukukitkaa, vaikka pyörät eivät luista, tai vastaukseksi annetaan tarkka arvo eikä alaraja.
- d-kohdassa poikkeamaksi annetaan $5\,\%$, jolloin unohtuu, että nopeus on kaavassa toisessa potenssissa.

### Hyväksytään myös
- b-kohdassa kulmakertoimen voi määrittää laskimen sovituksesta origon kautta ($k \approx 0{,}121\,\text{s}^2/\text{m}$, $a \approx 4{,}15\,\text{m/s}^2$) tai muusta kaukana origosta olevasta suoran pisteestä. Hidastuvuudet $4{,}0\text{–}4{,}4\,\text{m/s}^2$ hyväksytään, samoin c-kohdan kertoimet $0{,}41\text{–}0{,}45$.
- d-kohdassa vastaus $10{,}25\,\%$ tai "noin $10\,\%$".

## fy9-kokeellisuus-s7

### a)
**Annettu:** kuvaajassa viisi mittauspistettä: tukivoima $N = 5\,\text{N}\ldots 25\,\text{N}$ ja kitkavoima $F_\mu = 1{,}1\,\text{N}\ldots 5{,}4\,\text{N}$; jousivaa'an asteikkoväli $0{,}1\,\text{N}$
**Kysytty:** näkyykö systemaattista virhettä ja mitä kuvaaja kertoo satunnaisesta vaihtelusta
**Periaate:** Liukukitkavoima on suoraan verrannollinen tukivoimaan: $F_\mu = \mu N$. Siksi pisteiden pitäisi olla suoralla, joka kulkee origon kautta. Systemaattinen virhe on sama joka kerta, ja se siirtää kaikkia pisteitä samaan suuntaan. Satunnainen virhe vaihtelee arvaamattomasti, ja se hajottaa pisteitä molempiin suuntiin (luku *Mittaaminen ja mittauksen luotettavuus*).
**Kuvaajan lukeminen:** Pisteet ovat lähes suoralla, joka kulkee origon kautta. Pisteiden poikkeamat suorasta ovat enintään noin $0{,}1\,\text{N}$, ja poikkeamat ovat välillä ylös ja välillä alas.
**Mallivastaus:** Systemaattista virhettä ei näy. Jos jousivaaka olisi nollattu väärin, suora leikkaisi pystyakselin origon ylä- tai alapuolella. Silloin kaikki pisteet olisivat saman matkan päässä oikeasta paikastaan. Tässä suora kulkee origosta, joten nollakohta on kunnossa. Väärä asteikko eli kalibrointi antaisi silti suoran origon kautta, joten kaikkia systemaattisia virheitä ei voi sulkea pois.

Pisteiden hajonta suoran molemmin puolin on satunnaista vaihtelua. Syynä voi olla esimerkiksi vaa'an lukeman heiluminen vedettäessä. Hajonta on samaa suuruusluokkaa kuin asteikkoväli $0{,}1\,\text{N}$.
**Järkevyys:** Kun tukivoima on $0\,\text{N}$, kitkavoima on mallin mukaan nolla. Pisteisiin sovitettu suora kulkee origon kautta, joten aineisto sopii malliin. Poikkeamat ovat noin $2\,\%$ suurimmasta kitkavoimasta, joten vaihtelu on pientä.

### b)
**Annettu:** pisteet $(5\,\text{N};\ 1{,}1\,\text{N})$, $(10\,\text{N};\ 2{,}1\,\text{N})$, $(15\,\text{N};\ 3{,}3\,\text{N})$, $(20\,\text{N};\ 4{,}2\,\text{N})$ ja $(25\,\text{N};\ 5{,}4\,\text{N})$
**Kysytty:** liukukitkakerroin $\mu$ ja sen virhearvio $\Delta\mu$
**Periaate:** Liukukitkavoima $F_\mu = \mu N$. Pisteet ovat origon kautta kulkevalla suoralla, joten kerroin on kunkin pisteen suhde $F_\mu : N$ ja se on myös suoran kulmakerroin. Yksittäinen suhde vaihtelee mittausvirheen takia. Siksi tulos on suhteiden keskiarvo, ja virhearvio on vaihteluvälin puolikas.
**Kuvaajan lukeminen:** Kunkin pisteen koordinaatit on luettu kuvaajasta, ja ne ovat kohdassa Annettu.
**Kaava:** $\mu = \dfrac{F_\mu}{N}$ ja $\Delta\mu = \dfrac{\mu_\text{max} - \mu_\text{min}}{2}$
**Muunnokset:** Ei tarvita: voimat ovat newtoneina.
**Sijoitus:** $$
\begin{aligned}
\mu_1 &= \dfrac{1{,}1\,\text{N}}{5\,\text{N}} = 0{,}22 \\
\mu_2 &= \dfrac{2{,}1\,\text{N}}{10\,\text{N}} = 0{,}21 \\
\mu_3 &= \dfrac{3{,}3\,\text{N}}{15\,\text{N}} = 0{,}22 \\
\mu_4 &= \dfrac{4{,}2\,\text{N}}{20\,\text{N}} = 0{,}21 \\
\mu_5 &= \dfrac{5{,}4\,\text{N}}{25\,\text{N}} = 0{,}216
\end{aligned}
$$ $$
\begin{aligned}
\textstyle\sum\mu &= 0{,}22 + 0{,}21 + 0{,}22 \\
&\quad + 0{,}21 + 0{,}216 \\
&= 1{,}076 \\
\mu &= \dfrac{1{,}076}{5} \\
&= 0{,}215 \\
\Delta\mu &= \dfrac{0{,}22 - 0{,}21}{2} \\
&= 0{,}005
\end{aligned}
$$
**Vastaus:** $\mu = 0{,}215 \pm 0{,}005$. Tulos kirjoitetaan samalla desimaalilla kuin virhearvio. Virhearviossa on yksi merkitsevä numero.
**Järkevyys:** Puun ja pöydän liukukitkakerroin on tyypillisesti $0{,}2\text{–}0{,}4$, joten tulos on järkevä. Virhearvio $0{,}005 : 0{,}215 \approx 2\,\%$ on pieni, koska viiden pisteen suhteet ovat kaikki lähellä toisiaan.

### c)
**Annettu:** nollavirhe $F_0 = 0{,}3\,\text{N}$, vaa'an lukema $F_\text{lukema} = 2{,}4\,\text{N}$ ja tukivoima $N = 10\,\text{N}$
**Kysytty:** ryhmän saama kerroin $\mu_\text{ryhmä}$, oikea kerroin $\mu$, virheen suuruus prosentteina ja nollavirheen vaikutus kulmakertoimeen
**Periaate:** Kuormittamattomana vaaka näytti $0{,}3\,\text{N}$. Siksi jokaisessa lukemassa on $0{,}3\,\text{N}$ liikaa. Tämä on systemaattinen virhe, joka on joka kerta yhtä suuri. Oikea kitkavoima on lukema miinus nollavirhe.
**Kaava:** $\mu_\text{ryhmä} = \dfrac{F_\text{lukema}}{N}$, $\mu = \dfrac{F_\text{lukema} - F_0}{N}$ ja virhe $\dfrac{\mu_\text{ryhmä} - \mu}{\mu} \cdot 100\,\%$
**Muunnokset:** Ei tarvita.
**Sijoitus:** $$
\begin{aligned}
\mu_\text{ryhmä} &= \dfrac{2{,}4\,\text{N}}{10\,\text{N}} \\
&= 0{,}24 \\
\mu &= \dfrac{2{,}4\,\text{N} - 0{,}3\,\text{N}}{10\,\text{N}} \\
&= 0{,}21 \\
\text{virhe} &= \dfrac{0{,}24 - 0{,}21}{0{,}21} \cdot 100\,\% \\
&\approx 14\,\%
\end{aligned}
$$
**Vastaus:** Ryhmän kerroin on $0{,}24$, oikea kerroin $0{,}21$ ja virhe noin $14\,\%$ oikeasta arvosta. Kerroin kirjoitetaan kahdella merkitsevällä numerolla, kuten lukemat.
**Järkevyys:** Oikea arvo $0{,}21$ sopii a- ja b-kohdan mittaussarjaan ($0{,}215 \pm 0{,}005$). Virhe on suurin, kun kitkavoima on pieni, koska vakio $0{,}3\,\text{N}$ on silloin suuri osuus lukemasta.
**Nollavirhe ja kulmakerroin:** Nollavirhe lisää jokaiseen kitkavoimaan saman $0{,}3\,\text{N}$, joten kuvaajan suora siirtyy ylöspäin mutta pysyy yhtä jyrkkänä. Kulmakerroin $\dfrac{\Delta F}{\Delta N}$ lasketaan erotuksena, ja vakio kumoutuu. Siksi sovitetun suoran kulmakertoimesta saatava $\mu$ ei muutu. Suora vain leikkaisi pystyakselin kohdassa $0{,}3\,\text{N}$, ja siitä nollavirhe huomattaisiin.

### d)
**Kysytty:** kaksi mittauksen luotettavuutta heikentävää asiaa ja kokeen parannukset
**Periaate:** Arvioidaan, mitkä virhelähteet vaikuttavat tulokseen eniten ja miten kutakin voi pienentää (luku *Mittaaminen ja mittauksen luotettavuus*).
**Mallivastaus:** Ensimmäinen heikkous on vetonopeuden vaihtelu. Liukukitka mitataan vain, kun palikka liukuu tasaista vauhtia. Jos veto nykii, vaa'an lukema heiluu ja lukeman arviointi on epävarmaa. Parannus: käytetään voima-anturia ja tasaista vetolaitetta tai luetaan lukema vasta, kun nopeus on tasainen.

Toinen heikkous on, että jokaisella tukivoimalla on vain yksi mittaus ja asteikkoväli on $0{,}1\,\text{N}$. Lukeman epävarmuus on noin puolet asteikkovälistä, $0{,}05\,\text{N}$, ja pienellä tukivoimalla se on suuri osa tuloksesta. $$
\begin{aligned}
\dfrac{0{,}05\,\text{N}}{1{,}1\,\text{N}} &\approx 5\,\% \quad (N = 5\,\text{N}) \\
\dfrac{0{,}05\,\text{N}}{5{,}4\,\text{N}} &\approx 1\,\% \quad (N = 25\,\text{N})
\end{aligned}
$$ Parannus: jokainen mittaus toistetaan kolme kertaa ja lasketaan keskiarvo, mittauspisteitä lisätään ja suuria tukivoimia käytetään enemmän, jolloin suhteellinen virhe pienenee.

Pisteiden vaihtelu noin $0{,}1\,\text{N}$ on jousivaa'an asteikkovälin suuruinen. Vaa'an resoluutio rajoittaa siis tulosta.

### Yleisiä virheitä
- a-kohdassa pisteiden hajonta sekoitetaan systemaattiseen virheeseen: satunnainen vaihtelu ei siirrä kaikkia pisteitä samaan suuntaan.
- b-kohdassa kerroin lasketaan vain yhdestä pisteestä tai kuvaajan kulmakerroin luetaan väärin, esimerkiksi $\Delta N : \Delta F$.
- b-kohdan tulos kirjoitetaan epävarmuuden kannalta liian monella numerolla ($0{,}2152$) tai virhearvioksi otetaan yksittäisen pisteen poikkeama.
- c-kohdassa nollavirhe lisätään lukemaan eikä vähennetä siitä, tai prosenttiosuus lasketaan virheellisestä arvosta ($0{,}03 : 0{,}24 \approx 13\,\%$) eikä oikeasta.
- c-kohdassa väitetään, että nollavirhe muuttaa kulmakerrointa, vaikka se siirtää vain suoran paikkaa.

### Hyväksytään myös
- b-kohdassa $\mu$ voidaan lukea sovitetulta suoralta, esimerkiksi pisteestä $(25\,\text{N};\ 5{,}4\,\text{N})$ saadaan $0{,}216$. Kertoimet $0{,}21\text{–}0{,}22$ hyväksytään, ja virhearvio $\pm 0{,}01$, jos se on perusteltu ääriviivoilla.
- d-kohdassa muut perustellut virhelähteet, esimerkiksi pöydän pinnan pölyisyys.

## fy9-kokeellisuus-s8

### a)
**Annettu:** kuvaajan sovitettu suora; $B = \mu_0 n I$ ja $\mu_0 = 4\pi \cdot 10^{-7}\,\text{Vs/(Am)}$
**Kysytty:** suoran kulmakerroin $k$ ja kierrostiheys $n$
**Periaate:** Kaavassa $B = \mu_0 n I$ kenttä on suoraan verrannollinen virtaan, joten $(I, B)$-kuvaajan suoran kulmakerroin on $k = \mu_0 n$ (luku *Virtajohtimen ja käämin magneettikenttä*).
**Kuvaajan lukeminen:** Sovitetulta suoralta luetaan kaksi kaukana toisistaan olevaa pistettä: $(1{,}0\,\text{A};\ 2{,}5\,\text{mT})$ ja $(2{,}5\,\text{A};\ 6{,}2\,\text{mT})$.
**Kaava:** $k = \dfrac{\Delta B}{\Delta I}$ ja $n = \dfrac{k}{\mu_0}$
**Muunnokset:** $1\,\text{mT} = 10^{-3}\,\text{T}$, joten $k$ muutetaan yksikköön $\text{T/A}$.
**Sijoitus:** $$
\begin{aligned}
k &= \dfrac{6{,}2\,\text{mT} - 2{,}5\,\text{mT}}{2{,}5\,\text{A} - 1{,}0\,\text{A}} \\
&= 2{,}47\,\text{mT/A} \\
&= 2{,}47 \cdot 10^{-3}\,\text{T/A}
\end{aligned}
$$ $$
\begin{aligned}
n &= \dfrac{2{,}47 \cdot 10^{-3}\,\text{T/A}}{4\pi \cdot 10^{-7}\,\text{Vs/(Am)}} \\
&\approx 1{,}96 \cdot 10^{3}\,\text{1/m}
\end{aligned}
$$
**Vastaus:** $n \approx 2{,}0 \cdot 10^{3}\,\text{1/m}$ eli noin $20$ kierrosta senttimetrillä. Kaksi merkitsevää numeroa, koska luetut arvot ovat kaksinumeroisia.
**Järkevyys:** Tavallisessa koekäämissä on kymmeniä kierroksia senttimetrillä, joten luku on sopiva. Yksikkö: $\text{T/A} : \text{Vs/(Am)} = \text{1/m}$, koska $1\,\text{T} = 1\,\text{Vs/m}^2$.

### b)
**Annettu:** $B = 12\,\text{mT}$; kulmakerroin $k = 2{,}47\,\text{mT/A}$ a-kohdasta; suurin mitattu virta $2{,}5\,\text{A}$
**Kysytty:** tarvittava virta $I$ ja tuloksen luotettavuus
**Periaate:** Suora kulkee käytännössä origon kautta, joten $B = kI$.
**Kaava:** $I = \dfrac{B}{k}$
**Muunnokset:** Ei tarvita: sekä $B$ että $k$ ovat millitesloina.
**Sijoitus:** $$
\begin{aligned}
I &= \dfrac{12\,\text{mT}}{2{,}47\,\text{mT/A}} \\
&\approx 4{,}9\,\text{A}
\end{aligned}
$$
**Vastaus:** Tarvittava virta on noin $4{,}9\,\text{A}$, kaksi merkitsevää numeroa kuten luetuissa arvoissa.
**Järkevyys:** Virta on $4{,}9 : 2{,}5 \approx 2$ kertaa suurin mitattu virta, joten tulos on ekstrapolointi eli arvio mittausalueen ulkopuolelle. Mallin $B = \mu_0 n I$ mukaan riippuvuus pysyy suorana, mutta sitä ei ole mitattu tällä alueella. Lisäksi käämin johtimen ja virtalähteen on kestettävä tällainen virta. Tulos on siis vain arvio, ja se tarkistetaan mittaamalla.

Tarkistus: $4{,}9\,\text{A} \cdot 2{,}47\,\text{mT/A} \approx 12\,\text{mT}$.

### c)
**Annettu:** nollalukema $B_0 = 0{,}04\,\text{mT}$ virralla $0\,\text{A}$
**Kysytty:** nollalukeman suhteellinen osuus kentästä virroilla $0{,}50\,\text{A}$ ja $2{,}5\,\text{A}$, virheen tyyppi ja vaikutus kulmakertoimeen
**Periaate:** Virheen suhteellinen osuus on virhe jaettuna mittaustuloksella (luku *Mittaaminen ja mittauksen luotettavuus*). Virhe, joka on aina yhtä suuri eikä riipu virrasta, on systemaattinen.
**Kuvaajan lukeminen:** Virralla $0{,}50\,\text{A}$ kenttä on $B \approx 1{,}3\,\text{mT}$ ja virralla $2{,}5\,\text{A}$ se on $B \approx 6{,}2\,\text{mT}$.
**Kaava:** $\dfrac{B_0}{B} \cdot 100\,\%$
**Muunnokset:** Ei tarvita.
**Sijoitus:** $$
\begin{aligned}
\dfrac{B_0}{B(0{,}50\,\text{A})} &= \dfrac{0{,}04\,\text{mT}}{1{,}3\,\text{mT}} \\
&\approx 3\,\% \\
\dfrac{B_0}{B(2{,}5\,\text{A})} &= \dfrac{0{,}04\,\text{mT}}{6{,}2\,\text{mT}} \\
&\approx 0{,}6\,\%
\end{aligned}
$$
**Vastaus:** Nollalukema on noin $3\,\%$ kentästä virralla $0{,}50\,\text{A}$ ja noin $0{,}6\,\%$ virralla $2{,}5\,\text{A}$. Tulokset on pyöristetty yhteen merkitsevään numeroon, koska nollalukeman $0{,}04\,\text{mT}$ tarkkuus on yksi numero. Virhe on systemaattinen: se on vakio, samansuuntainen eikä riipu virrasta. Syynä voi olla esimerkiksi Maan magneettikenttä tai anturin nollapisteen virhe. Vakio siirtää kaikkia pisteitä yhtä paljon, joten suoran kulmakerroin ei muutu ja vain leikkauskohta pystyakselilla siirtyy.
**Järkevyys:** Osuus pienenee, kun kenttä kasvaa, koska sama vakio on pienempi osa suuresta lukemasta. Pienellä virralla virhe vaikuttaisi tulokseen eniten, jos tulos laskettaisiin yhdestä pisteestä.

### d)
**Kysytty:** sopiiko malli $B \propto I$ mittaukseen ja miten koetta parannetaan
**Periaate:** Mallin sopivuutta arvioidaan sen perusteella, ovatko pisteet suoralla ja onko poikkeama satunnaista. Virhelähteille etsitään keinot pienentää niitä (luku *Mittaaminen ja mittauksen luotettavuus*).
**Mallivastaus:** Pisteet ovat lähes suoralla ja poikkeavat siitä vain vähän, välillä ylös ja välillä alas. Malli $B \propto I$ sopii siis virta-alueelle $0\text{–}2{,}5\,\text{A}$, ja satunnainen vaihtelu on pientä. Malli pätee vain käämin keskellä, jossa kenttä on lähes tasainen, ja vain pitkälle käämille, jonka sisällä ei ole rautaa.

Systemaattinen virhe, nollalukema $0{,}04\,\text{mT}$, poistetaan mittaamalla lukema virran ollessa nolla ja vähentämällä se kaikista lukemista. Toinen keino on kääntää virran suunta ja laskea $B$ lukemien erotuksen puolikkaana. Silloin vakiokenttä kumoutuu.

Toinen heikkous on, että jokaisella virralla on vain yksi lukema. Mittaukset toistetaan ja otetaan keskiarvo. Lisäksi lämpenevässä käämissä virta voi ajautua, jos virtalähde säätää jännitettä, tai anturin lukema voi ajautua lämpötilan mukana. Siksi virta luetaan jokaisen kenttälukeman yhteydessä ja pidetään päällä vain lyhyen aikaa.

### Yleisiä virheitä
- a-kohdassa kulmakerroin luetaan mittauspisteistä, jotka ovat lähekkäin, tai suoran jyrkkyys lasketaan yksikössä $\text{mT/A}$ ilman muunnosta teslaksi, jolloin $n$ tulee $1000$ kertaa liian suureksi.
- b-kohdassa kulmakerroin käännetään väärin päin ($I = kB$) tai tuloksen luotettavuutta ei arvioida, vaikka tulos on mittausalueen ulkopuolella.
- c-kohdassa nollalukemaa pidetään satunnaisena virheenä, tai väitetään, että se muuttaa kulmakerrointa.
- d-kohdassa virhelähteen nimeämisestä puuttuu sen vaikutus tulokseen tai parannus.

### Hyväksytään myös
- a-kohdassa kulmakertoimeksi $2{,}4\text{–}2{,}5\,\text{mT/A}$ ja kierrostiheydeksi $1{,}9 \cdot 10^3\text{–}2{,}0 \cdot 10^3\,\text{1/m}$.
- b-kohdassa $4{,}8\text{–}5{,}0\,\text{A}$, kun kulmakerroin on luettu muista suoran pisteistä.

## fy9-kokeellisuus-s9

### a)
**Kysytty:** kytkentäkaavio mittauksesta
**Kuvaaja:** Piirrosmerkit ovat standardin mukaiset: paristossa pitkä ohut viiva on plusnapa ja lyhyt paksu viiva miinusnapa, mittarit ovat ympyröitä ja muuttuvassa vastuksessa on vino nuoli. Ampeerimittari mittaa virtaa, joten se kytketään sarjaan pariston ja muuttuvan vastuksen kanssa. Volttimittari mittaa jännitettä, joten se kytketään muuttuvan vastuksen rinnalle (luku *Mittaukset virtapiirissä*).

<svg data-fig="fy9ko-s9-kaavio" viewBox="0 0 600 320" role="img" aria-label="Kytkentäkaavio mittauksesta. Suorakulmion muotoisessa silmukassa on vasemmalla pystyssä paristo, plusnapa ylhäällä, yläreunassa ampeerimittari eli ympyrä, jossa on A, ja oikeassa reunassa muuttuva vastus eli suorakulmio, jonka läpi on piirretty vino nuoli. Volttimittari eli ympyrä, jossa on V, on omalla johdollaan muuttuvan vastuksen rinnalla: sen johdot liittyvät pisteissä ampeerimittarin oikealla puolella olevaan yläreunan johtoon ja alareunan johtoon. Ampeerimittari on siis sarjassa pariston ja volttimittarin liitoskohdan välissä." style="max-width:100%;font-size:24px">
  <polyline points="160,80 470,80 470,270 160,270 160,80" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="miter" stroke-linecap="square"/>
  <polyline points="380,80 380,270" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="miter" stroke-linecap="square"/>
  <circle cx="380" cy="80" r="6" fill="#1f2933"/>
  <circle cx="380" cy="270" r="6" fill="#1f2933"/>
  <rect x="130" y="162" width="60" height="16" fill="#ffffff"/>
  <line x1="136" y1="164" x2="184" y2="164" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="149" y1="176" x2="171" y2="176" stroke="#1f2933" stroke-width="7" stroke-linecap="butt"/>
  <circle cx="260" cy="80" r="21" fill="#ffffff" stroke="#1f2933" stroke-width="3"/>
  <foreignObject x="245" y="65.5" width="30" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{A}$</div></foreignObject>
  <circle cx="380" cy="175" r="21" fill="#ffffff" stroke="#1f2933" stroke-width="3"/>
  <foreignObject x="365" y="160.5" width="30" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{V}$</div></foreignObject>
  <rect x="460" y="150" width="20" height="50" fill="#ffffff" stroke="#1f2933" stroke-width="3"/>
  <line x1="446" y1="214" x2="488" y2="147.5" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M494,138 L492,151 L483,145.5 Z" fill="#1f2933" stroke-linejoin="round"/>
  <foreignObject x="105" y="135.5" width="22" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$+$</div></foreignObject>
  <foreignObject x="105" y="175.5" width="22" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$-$</div></foreignObject>
  <foreignObject x="196" y="155.5" width="90" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$\text{paristo}$</div></foreignObject>
  <foreignObject x="365" y="283.5" width="210" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{muuttuva vastus}$</div></foreignObject>
</svg>

**Mallivastaus:** Silmukassa ovat paristo, ampeerimittari ja muuttuva vastus sarjassa. Volttimittarin johdot liittyvät muuttuvan vastuksen molemmille puolille, joten volttimittari on sen rinnalla. Ampeerimittari on pariston ja volttimittarin liitoskohdan välissä.

### b)
**Annettu:** $(I, U)$-taulukko; malli $U = E - R I$; ensimmäinen rivi $(0{,}10\,\text{A};\ 4{,}29\,\text{V})$ ja viimeinen rivi $(0{,}50\,\text{A};\ 3{,}37\,\text{V})$
**Kysytty:** lähdejännite $E$ ja resistanssi $R$, joka pienentää jännitettä
**Periaate:** Malli $U = E - R I$ on suoran yhtälö: kun $U$ esitetään virran $I$ funktiona, kulmakerroin on $-R$ ja suoran arvo virralla nolla on $E$. Pisteisiin sovitetaan suora. Se kulkee tässä ensimmäisen ja viimeisen pisteen kautta, joten kulmakerroin luetaan niistä (luku *Lähdejännite ja sisäinen resistanssi*).
**Kaava:** $R = -\dfrac{\Delta U}{\Delta I}$ ja $E = U + R I$
**Muunnokset:** Ei tarvita: suureet ovat jo voltteina ja ampeereina.
**Sijoitus:** $$
\begin{aligned}
R &= -\dfrac{3{,}37\,\text{V} - 4{,}29\,\text{V}}{0{,}50\,\text{A} - 0{,}10\,\text{A}} \\
&= 2{,}3\,\Omega
\end{aligned}
$$ $$
\begin{aligned}
E &= 4{,}29\,\text{V} + 2{,}3\,\Omega \cdot 0{,}10\,\text{A} \\
&= 4{,}52\,\text{V}
\end{aligned}
$$
**Vastaus:** $R \approx 2{,}3\,\Omega$ ja $E \approx 4{,}52\,\text{V}$. $R$ saa kaksi merkitsevää numeroa, koska $\Delta U = 0{,}92\,\text{V}$ ja $\Delta I = 0{,}40\,\text{A}$ ovat kaksinumeroisia. $E$ saa kaksi desimaalia kuten jännitelukemat.
**Järkevyys:** $E$ vastaa pariston merkintää $4{,}5\,\text{V}$. Viimeinen rivi antaa saman: $E = 3{,}37\,\text{V} + 2{,}3\,\Omega \cdot 0{,}50\,\text{A} = 4{,}52\,\text{V}$.

### c)
**Annettu:** $R = 2{,}3\,\Omega$, ampeerimittarin resistanssi $R_\text{A} = 0{,}50\,\Omega$
**Kysytty:** pariston sisäinen resistanssi $R_\text{s}$ ja b-kohdan tuloksen virhe prosentteina
**Periaate:** Ampeerimittari on pariston ja volttimittarin liitoskohdan välissä, joten jännite pienenee sekä pariston sisäisen resistanssin että ampeerimittarin yli: $U = E - (R_\text{s} + R_\text{A}) I$. Suoran kulmakerroin on siis $-(R_\text{s} + R_\text{A})$, ja $R = R_\text{s} + R_\text{A}$ (luku *Lähdejännite ja sisäinen resistanssi*). Virhe on systemaattinen.
**Kaava:** $R_\text{s} = R - R_\text{A}$ ja virhe $\dfrac{R - R_\text{s}}{R_\text{s}} \cdot 100\,\% = \dfrac{R_\text{A}}{R_\text{s}} \cdot 100\,\%$
**Muunnokset:** Ei tarvita: kaikki suureet ovat ohmeina.
**Sijoitus:** $$
\begin{aligned}
R_\text{s} &= 2{,}3\,\Omega - 0{,}50\,\Omega \\
&= 1{,}8\,\Omega
\end{aligned}
$$ $$
\begin{aligned}
&\dfrac{R_\text{A}}{R_\text{s}} \cdot 100\,\% \\
&= \dfrac{0{,}50\,\Omega}{1{,}8\,\Omega} \cdot 100\,\% \\
&= 27{,}8\,\% \\
&\approx 28\,\%
\end{aligned}
$$
**Vastaus:** Pariston sisäinen resistanssi on $1{,}8\,\Omega$ ja b-kohdan tulos on noin $28\,\%$ liian suuri. Erotus on yhdellä desimaalilla, koska $R$ on annettu vain kahdella merkitsevällä numerolla. Prosentti on kahdella merkitsevällä numerolla.
**Järkevyys:** Ampeerimittarin osuus b-kohdan tuloksesta on $\tfrac{0{,}50}{2{,}3} \approx 22\,\%$, joten sen vaikutus on merkittävä: mittarin $0{,}50\,\Omega$ on yli neljännes pariston omasta resistanssista $1{,}8\,\Omega$. Vanhan pariston resistanssi $1{,}8\,\Omega$ on suurempi kuin uuden pariston, mikä on odotettavaa.

### d)
**Kysytty:** riittääkö toistaminen, kytkennän muutos ja sen näkyminen aineistossa
**Periaate:** Toistaminen vaimentaa satunnaisvirhettä, mutta systemaattinen virhe on joka mittauksessa samansuuntainen ja pysyy keskiarvossa. Systemaattinen virhe poistetaan muuttamalla menetelmää (luku *Mittaaminen ja mittauksen luotettavuus*).
**Mallivastaus:** Toistaminen ei riitä. Ampeerimittarin $0{,}50\,\Omega$ pienentää volttimittarin näyttämää joka kerta määrällä $R_\text{A} I$, joka on sama, kun virta on sama, joten viiden mittauksen keskiarvossa virhe on yhä mukana. Se on systemaattinen virhe.

Volttimittari kytketään suoraan pariston napojen yli, jolloin se mittaa vain napajännitteen. Ampeerimittari jää sarjaan muuttuvan vastuksen kanssa ja mittaa edelleen koko virran.

Parannus näkyisi aineistossa. Virralla $0{,}50\,\text{A}$ pariston oma jännitehäviö on $R_\text{s} I = 1{,}8\,\Omega \cdot 0{,}50\,\text{A} = 0{,}90\,\text{V}$ ja jännite olisi $3{,}62\,\text{V}$ eikä $3{,}37\,\text{V}$. Suoran kulmakerroin olisi $-1{,}8\,\Omega$ eikä $-2{,}3\,\Omega$, mutta lähdejännite $4{,}52\,\text{V}$ ei muuttuisi. Tulos $R = 2{,}3\,\Omega$ oli noin $28\,\%$ liian suuri, kun taas lähdejännite oli luotettava.

### Yleisiä virheitä
- a-kohdassa volttimittari piirretään sarjaan tai ampeerimittari rinnalle, tai piiri jää auki.
- b-kohdassa kulmakertoimen merkki unohtuu ja $R$ tulee negatiiviseksi, tai $E$ luetaan taulukon ensimmäisestä jännitteestä ilman virran huomioimista.
- c-kohdassa ampeerimittarin resistanssi lisätään eikä vähennetä ($2{,}8\,\Omega$), tai virhe lasketaan suhteessa b-kohdan tulokseen ($22\,\%$) eikä oikeaan arvoon.
- d-kohdassa väitetään, että toistaminen poistaa virheen, tai nimetään virhe satunnaiseksi.

### Hyväksytään myös
- b-kohdassa $R$ välillä $2{,}2\text{–}2{,}4\,\Omega$, kun kulmakerroin on laskettu muista riveistä tai sovitteesta, ja $E$ välillä $4{,}50\text{–}4{,}54\,\text{V}$.

## fy9-kokeellisuus-s10

### a)
**Annettu:** $\alpha_1 = 22^\circ \ldots 72^\circ$ ja $\alpha_2 = 15^\circ \ldots 41^\circ$
**Kysytty:** taitekerroin $n$
**Periaate:** Taittumislaki $\sin\alpha_1 = n \sin\alpha_2$ on suoran yhtälö: kun $\sin\alpha_1$ esitetään $\sin\alpha_2$:n funktiona, kulmakerroin on $n$. Pisteisiin sovitetaan suora. Sen kulmakerroin on tässä lähes sama kuin ensimmäisen ja viimeisen rivin välillä, joten se lasketaan niistä (luku *Valon heijastuminen ja taittuminen*).
**Kaava:** $n = \dfrac{\Delta(\sin\alpha_1)}{\Delta(\sin\alpha_2)} = \dfrac{\sin\alpha_{1,6} - \sin\alpha_{1,1}}{\sin\alpha_{2,6} - \sin\alpha_{2,1}}$
**Muunnokset:** Ei tarvita: kulmat ovat asteina ja laskin käyttää asteita.
**Sijoitus:** $$
\begin{aligned}
n &= \dfrac{\sin 72^\circ - \sin 22^\circ}{\sin 41^\circ - \sin 15^\circ} \\
&= \dfrac{0{,}951 - 0{,}375}{0{,}656 - 0{,}259} \\
&= \dfrac{0{,}576}{0{,}397} \\
&\approx 1{,}45
\end{aligned}
$$
**Vastaus:** $n \approx 1{,}45$. Kulmat on luettu kokonaisina asteina, joten tulos on vain kahden merkitsevän numeron tarkkuudella: kun jokaista lukemaa siirretään $\pm 0{,}5^\circ$ haitallisimmalla tavalla, $n$ vaihtelee välillä noin $1{,}37\text{–}1{,}54$, joten epävarmuus on noin $\pm 0{,}08$. Välitulos $1{,}45$ pidetään mukana d-kohdan vertailua varten.
**Järkevyys:** Taitekerroin on suurempi kuin $1$, koska valo kulkee levyssä ilmaa hitaammin, ja noin $1{,}5$ on tavallinen muovin arvo.

### b)
**Kysytty:** sädekuvio tulokulmalla $50^\circ$ ja taitekulma $\alpha_2$
**Kuvaaja:** Piirretään ensin pinta ja sen normaali katkoviivalla säteen osumapisteeseen. Tuleva säde piirretään ilmasta normaaliin nähden kulmaan $50^\circ$. Valo kulkee levyssä ilmaa hitaammin, joten säde taittuu normaalia kohti. Taitekulma saadaan taittumislaista: $$
\begin{aligned}
\sin\alpha_2 &= \dfrac{\sin\alpha_1}{n} \\
&= \dfrac{\sin 50^\circ}{1{,}49} \\
&= 0{,}514
\end{aligned}
$$ Siis $\alpha_2 = \sin^{-1}(0{,}514) \approx 30{,}9^\circ$.


<svg data-fig="fy9ko-s10-kuvio" viewBox="0 0 600 350" role="img" aria-label="Sädekuvio: valonsäde tulee ilmasta akryylilevyyn. Levyn pinta on vaakasuora viiva ja levy sen alapuolella. Pinnan normaali on pystysuora katkoviiva säteen osumapisteessä. Tuleva säde saapuu ylävasemmalta ja muodostaa normaalin kanssa kulman alfa yksi, 50 astetta. Taittunut säde jatkuu levyssä alaoikealle ja muodostaa normaalin kanssa pienemmän kulman alfa kaksi, noin 31 astetta. Molemmat kulmat on mitattu normaalista eikä pinnasta, ja säteissä on nuolet etenemissuuntaan. Ilma on pinnan yläpuolella ja akryyli alapuolella." style="max-width:100%;font-size:24px">
  <rect x="60" y="170" width="480" height="170" fill="#eef5f9" stroke="none" stroke-width="0"/>
  <line x1="60" y1="170" x2="540" y2="170" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="300" y1="30" x2="300" y2="340" stroke="#6b7480" stroke-width="2" stroke-linecap="butt" stroke-dasharray="7 6"/>
  <path d="M300,90 A80,80 0 0 1 238.5,118.5" fill="none" stroke="#1971c2" stroke-width="2.5" stroke-linejoin="round"/>
  <path d="M300,240 A70,70 0 0 0 336,230" fill="none" stroke="#1971c2" stroke-width="2.5" stroke-linejoin="round"/>
  <line x1="185" y1="73.5" x2="285" y2="157" stroke="#1f2933" stroke-width="4" stroke-linecap="butt"/>
  <path d="M298,168 L279,162.5 L289.5,150 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="300" y1="170" x2="368.5" y2="284" stroke="#1f2933" stroke-width="4" stroke-linecap="butt"/>
  <path d="M377,298.5 L361,287.5 L375,279 Z" fill="#1f2933" stroke-linejoin="round"/>
  <foreignObject x="221.5" y="47.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#1971c2">$\alpha_1$</div></foreignObject>
  <foreignObject x="323.5" y="275.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#1971c2">$\alpha_2$</div></foreignObject>
  <foreignObject x="314" y="25.5" width="110" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$\text{normaali}$</div></foreignObject>
  <foreignObject x="70" y="133.5" width="60" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$\text{ilma}$</div></foreignObject>
  <foreignObject x="70" y="179.5" width="90" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$\text{akryyli}$</div></foreignObject>
</svg>

**Mallivastaus:** Kuvassa normaali on katkoviivalla ja molemmat kulmat on mitattu siitä. Tuleva säde saapuu ilmasta kulmassa $50^\circ$, ja taittunut säde jatkuu levyssä normaalin toisella puolella kulmassa $30{,}9^\circ$. Taitekulma on tulokulmaa pienempi, ja säteissä on nuolet etenemissuuntaan.

### c)
**Annettu:** $\Delta\alpha = 0{,}5^\circ$; tulokulmat $20^\circ$ ja $70^\circ$
**Kysytty:** $\sin\alpha$:n suhteellinen epävarmuus $\varepsilon$ kummallakin kulmalla
**Periaate:** Kulman pieni muutos $\Delta\alpha$ muuttaa sinin arvoa $\Delta(\sin\alpha) \approx \cos\alpha \cdot \Delta\alpha$, kun $\Delta\alpha$ on radiaaneina. (Saman voi laskea ääriarvoista, esimerkiksi $\sin 20{,}5^\circ - \sin 20^\circ$.) Suhteellinen epävarmuus on epävarmuus jaettuna mitatulla arvolla (luku *Mittaaminen ja mittauksen luotettavuus*).
**Kaava:** $\varepsilon = \dfrac{\Delta(\sin\alpha)}{\sin\alpha} = \dfrac{\cos\alpha \cdot \Delta\alpha}{\sin\alpha} = \dfrac{\Delta\alpha}{\tan\alpha}$
**Muunnokset:** $\Delta\alpha = 0{,}5^\circ \cdot \dfrac{\pi}{180^\circ} = 0{,}00873$
**Sijoitus:** $$
\begin{aligned}
\varepsilon(20^\circ) &= \dfrac{0{,}00873}{\tan 20^\circ} \\
&\approx 0{,}0240 \\
&= 2{,}4\,\%
\end{aligned}
$$ $$
\begin{aligned}
\varepsilon(70^\circ) &= \dfrac{0{,}00873}{\tan 70^\circ} \\
&\approx 0{,}00318 \\
&= 0{,}32\,\%
\end{aligned}
$$
**Vastaus:** $\varepsilon(20^\circ) \approx 2{,}4\,\%$ ja $\varepsilon(70^\circ) \approx 0{,}32\,\%$. Kaksi merkitsevää numeroa, koska tulokulmat $20^\circ$ ja $70^\circ$ on annettu kahdella numerolla. Epävarmuuden $0{,}5^\circ$ arvio on karkea, joten kaksi numeroa kertovat lähinnä suhteen $7{,}5$. Pienellä kulmalla epävarmuus on noin $7{,}5$-kertainen suureen kulmaan verrattuna, joten mittaus on tarkempi suurella kulmalla.
**Järkevyys:** Kulman sini kasvaa jyrkästi pienillä kulmilla ja hitaasti suurilla, joten sama lukemisvirhe on suhteessa suurempi, kun kulma on pieni. Mittausalue valitaan siis pääosin suurille tulokulmille. Aivan lähellä $90^\circ$ säde kulkee pinnan suuntaisesti ja sen suunta on vaikea lukea, joten ääripäätä ei käytetä.

### d)
**Annettu:** nollakohdan lukema $2^\circ$; korjatut kulmat $\alpha_1 = 20^\circ \ldots 70^\circ$ ja $\alpha_2 = 13^\circ \ldots 39^\circ$ (jokaisesta lukemasta vähennetään $2^\circ$)
**Kysytty:** korjattu taitekerroin sekä virheen laji, suunta ja torjuntakeino
**Periaate:** Kun säde kulkee normaalia pitkin, tulokulman pitäisi olla nolla. Lukema $2^\circ$ osoittaa, että kulmakiekon nollakohta on $2^\circ$ pielessä, ja jokainen lukema on $2^\circ$ liian suuri. Virhe on systemaattinen, koska se on joka lukemassa samansuuntainen (luku *Mittaaminen ja mittauksen luotettavuus*).
**Kaava:** $n = \dfrac{\Delta(\sin\alpha_1)}{\Delta(\sin\alpha_2)}$
**Muunnokset:** Ei tarvita: kulmat ovat asteina.
**Sijoitus:** $$
\begin{aligned}
n &= \dfrac{\sin 70^\circ - \sin 20^\circ}{\sin 39^\circ - \sin 13^\circ} \\
&= \dfrac{0{,}940 - 0{,}342}{0{,}629 - 0{,}225} \\
&= \dfrac{0{,}598}{0{,}404} \\
&\approx 1{,}48
\end{aligned}
$$
**Vastaus:** Korjattu taitekerroin on $n \approx 1{,}48$. Virhe oli systemaattinen ja vei tulosta alaspäin: korjaamaton $1{,}45$ oli noin $2{,}6\,\%$ liian pieni ja korjattu on enää noin $0{,}8\,\%$ alle valmistajan arvon $1{,}49$. Toistaminen ei poistaisi virhettä, koska se on joka kerta sama. Se estetään tarkistamalla nollakohta ennen mittausta lähettämällä säde pitkin normaalia ja vähentämällä lukema kaikista kulmista tai asettamalla kiekko uudelleen.
**Järkevyys:** Korjattu tulos on lähempänä valmistajan arvoa, ja jäljelle jäävä ero $0{,}01$ on samaa luokkaa kuin epävarmuus, joka syntyy kulmien lukemisesta kokonaisina asteina.

### Yleisiä virheitä
- a-kohdassa kulmat mitataan pinnasta eikä normaalista, tai $n$ lasketaan kulmien suhteena $\alpha_1 : \alpha_2$ eikä sinien suhteena.
- b-kohdassa taittunut säde piirretään normaalista poispäin tai samalle puolelle kuin tuleva säde, ja normaali puuttuu.
- c-kohdassa epävarmuus jätetään asteiksi eikä muunneta radiaaneiksi, tai todetaan, että pienellä kulmalla mittaus on tarkempi.
- d-kohdassa kulmakiekon virhettä pidetään satunnaisena tai se vähennetään vain toisesta kulmasta.

### Hyväksytään myös
- a-kohdassa $n$ välillä $1{,}43\text{–}1{,}47$, kun sinit on pyöristetty eri tavalla.
- c-kohdassa sinin epävarmuus ääriarvoista ($\sin 20{,}5^\circ - \sin 20^\circ$ ja $\sin 70{,}5^\circ - \sin 70^\circ$): $\varepsilon \approx 2{,}4\,\%$ ja $0{,}31\,\%$.
- d-kohdassa $n$ välillä $1{,}46\text{–}1{,}50$, kun sinit on pyöristetty eri tavalla.
