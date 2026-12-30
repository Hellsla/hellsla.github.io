# FY5: suomen kielen läpiluku (työjono 121.8)

Alla on ensin tilanne vaiheen 2 jälkeen ja sitten vaiheen 1 luettelo sellaisena kuin se tehtiin. Luettu 30.12.2026: FY5:n luvut 1–17 (oppitunti, tutki-osio simulaatioineen, tehtävät, ratkaisut, lopputarkistus, kalvot ja kuvien tekstit), esimerkkikoe, Sovella itsenäisesti ja rutiinitehtävät.

Kolme aliagenttia luki tekstit ensin. Sen jälkeen työistunto tarkisti jokaisen löydöksen virkkeen yhteydessä: osa hylättiin ja osa ehdotuksista kirjoitettiin uudelleen. Jokainen kohta "Nyt" löytyy sanasta sanaan nykyisestä tekstistä.

**Löydöksiä on 682: luokka A 650 ja luokka B 32.** Painon mukaan: tehtävä tai virke jää epäselväksi tai sanoo väärän asian 42 (merkitty huutomerkillä), selvä kielivirhe tai kömpelö rakenne 522, pieni korjaus 118.

- **A** = vain kieli, merkitys ei muutu.
- **B** = koskee turvallisuusohjetta, muuttaa sisältöä tai vastausta, vaatii uutta tekstiä tai koskee virkettä, jonka opettaja on hyväksynyt sanasta sanaan.

Sama luettelo koneluettavana: `loydokset.json`.

## Vaihe 2: tehdyt muutokset

Luokan A 650 rivistä on tehty 646 ja jätetty tekemättä 4 (perusteet alla). Luokan B 32 rivistä on tehty 20 (pelkkä kieli, lupa B 1192), ja loput 12 opettajan hyväksymin sanamuodoin (B 1220, kohdat 44–55, `asia.md`). Rivin tila on tiedostossa `loydokset.json` (`tila`; jos sanamuoto poikkeaa ehdotuksesta, `tehty_muodossa`). Kaikki muutokset vanha -> uusi ovat tiedostossa `muutokset.json`. Yhtään vastausta, lukuarvoa, id:tä, tarkistimen arvoa, avainta tai valintojen järjestystä ei ole muutettu; viiden käsitetehtävän vastausteksti muuttui samalla sanamuodolla kuin oikea vaihtoehto.

`lang/fi.json`: läpiluvussa ei löytynyt korjattavaa, joten `jaetut.json` on tyhjä.

### Ei tehdä: makuasia

| Id | Nyt | Ehdotus, jota ei tehdä | Peruste |
| --- | --- | --- | --- |
| fy5-4/11 | Kun aikaväliä pienennetään, | Kun aikaväliä lyhennetään, | yhtä hyvä: "aikaväliä pienennetään" on matematiikan vakiintunut sanonta |
| fy5-8/24 | jouset puristuvat lisää $3{,}0\,\text{cm}$. | jouset puristuvat $3{,}0\,\text{cm}$ lisää. | yhtä hyvä: molemmat sanajärjestykset ovat luonnollisia |
| fy5-15/16 | Joka 20 desibelin välein intensiteetti on sata kertaa suurempi | Aina kun taso kasvaa 20 desibeliä, intensiteetti kasvaa satakertaiseksi | kuvan näkymätön tekstivastine (aria-label); muutos vaatisi fysiikan ja pedagogiikan täydet katselmoinnit |
| koe/1 | Oikea vastaus on $2$ p, väärä tai puuttuva $0$ p. | Oikeasta vastauksesta saa $2$ p, väärästä tai puuttuvasta $0$ p. | yhtä hyvä: sama virke on kaikkien kurssien kokeissa, joten se vaihdettaisiin kaikissa samalla kertaa |

### Sama virke tai ilmaus muualla (korjattu samalla sanamuodolla)

| Tiedosto | Vanha | Uusi |
| --- | --- | --- |
| fy5-1/exercises/solutions.md | Noin kolmasosametrin varrella momentti on noin kolmasosa voiman lukuarvosta, | Kun varsi on noin kolmasosametri, momentin lukuarvo on noin kolmasosa voiman lukuarvosta, |
| fy5-2/inquiry.json | Vertaa ennusteitasi kokeiden mallin arvoihin | Vertaa ennusteitasi kokeissa saamiisi mallin arvoihin |
| fy5-6/inquiry.json | Vertaa ennusteitasi kokeiden mallin arvoihin | Vertaa ennusteitasi kokeissa saamiisi mallin arvoihin |
| fy5-4/inquiry.json | loivemmin kuin rata, ja sitä suoremmin mitä suurempi nopeus, ja ajautuu | loivemmin kuin rata, sitä loivemmin, mitä suurempi nopeus on, ja ajautuu |
| fy5-4/lesson.md | Se on todellisten voimien summa, ei oma voimansa. | Se on todellisten voimien summa, ei erillinen voima. |
| fy5-4/exercises/solutions.md | on kokonaisvoiman suuruus eikä oma voimansa, | on kokonaisvoiman suuruus eikä erillinen voima, |
| fy5-4/kalvot.json | Keskeisvoima ei ole oma voimansa: se on | Keskeisvoima ei ole erillinen voima: se on |
| fy5-4/exercises/exercises.json | "caption": "Narun voima" | "caption": "Narun jännitysvoima" |
| fy5-5/exercises/solutions.md | keskipisteestä, ei pinnalta. | keskipisteestä, ei pinnasta. |
| fy5-5/exercises/exercises.json | mutta sen pintakenttä on silti lähes sama. | mutta gravitaatiokentän voimakkuus sen pinnalla on silti lähes sama. |
| fy5-5/exercises/solutions.md | Neptunuksen pintakenttä on $1{,}25$-kertainen Uranuksen kenttään verrattuna, | gravitaatiokentän voimakkuus Neptunuksen pinnalla on $1{,}25$-kertainen Uranuksen pinnalla olevaan verrattuna, |
| fy5-5/exercises/solutions.md | vertailu tunnettuun arvoon ja kuvaajan $F$ suhteessa $\tfrac{1}{r^2}$ muoto | vertailu tunnettuun arvoon ja kuvaajan muoto, kun $F$ esitetään suureen $\tfrac{1}{r^2}$ funktiona |
| fy5-5/exercises/solutions.md | kuvaajan $F$ suhteessa $\tfrac{1}{r^2}$ pitäisi olla origon kautta kulkeva suora, | voiman $F$ kuvaajan suureen $\tfrac{1}{r^2}$ funktiona pitäisi olla origon kautta kulkeva suora, |
| fy5-5/exercises/solutions.md | Jos piirretään $g$ suhteessa $\tfrac{1}{(R + h)^2}$, | Jos $g$ piirretään suureen $\tfrac{1}{(R + h)^2}$ funktiona, |
| fy5-5/exercises/exercises.json | on neljä kertaa B:n, | on neljä kertaa asteroidin B kiihtyvyys, |
| fy5-5/exercises/exercises.json | Mikä päättely tuottaa vastauksesi? | Miten päättelit vastauksesi? |
| fy5-6/inquiry.json | joten säteen nelinkertaistuminen pienentää nopeutta tekijällä $\\tfrac{1}{\\sqrt{4}} = \\tfrac{1}{2}$. | joten kun säde nelinkertaistuu, nopeus on $\\tfrac{1}{\\sqrt{4}} = \\tfrac{1}{2}$ alkuperäisestä. |
| fy5-6/exit-ticket.json | jos satelliitin nopeus ei ole sen radan ympyräradan nopeus | jos satelliitin nopeus ei ole se, jonka ympyrärata tällä etäisyydellä vaatii, |
| fy5-6/exercises/solutions.md | Keskipakovoima ei ole voima, | Keskipakoisvoima ei ole voima, |
| fy5-7/kalvot.json | miten keinun liikkeen voisi kertoa muutamalla luvulla? | miten keinun liikettä voisi kuvata muutamalla luvulla? |
| fy5-7/kalvot.json | Millä luvuilla keinun liikkeen voi kertoa? | Millä luvuilla keinun liikettä voi kuvata? |
| fy5-8/exercises/solutions.md | kaksi merkitsevää numeroa, joilla kuvaajan arvot voi lukea. | kaksi merkitsevää numeroa, koska kuvaajan arvot voi lukea sillä tarkkuudella. |
| fy5-8/exercises/solutions.md | mutta venytys tehdään myös kaksi kertaa pidemmällä matkalla, ja | mutta myös venytysmatka on kaksinkertainen, ja |
| fy5-9/inquiry.json | käsin ajanoton epävarmuus noin | käsin tehdyn ajanoton epävarmuus noin |
| fy5-9/inquiry.json | mutta käsin ajanotossa reaktioaika | mutta käsin tehdyssä ajanotossa reaktioaika |
| fy5-9/lesson.md | kuin käsin ajanoton epävarmuus | kuin käsin tehdyn ajanoton epävarmuus |
| fy5-9/exercises/solutions.md | kuin käsin ajanoton epävarmuus | kuin käsin tehdyn ajanoton epävarmuus |
| fy5-9/exercises/solutions.md | palauttava voima jää harmonista pienemmäksi | palauttava voima jää pienemmäksi kuin harmoninen voima |
| fy5-9/exercises/exercises.json | on $10{,}0\\,{}^\\circ$ kulmassa pystysuoraan | on $10{,}0\\,{}^\\circ$:n kulmassa pystysuoraan |
| fy5-9/exercises/solutions.md | $60\,{}^\circ$ lähtökulmalla | $60\,{}^\circ$:n lähtökulmalla |
| fy5-9/inquiry.json | \\tfrac{l}{g}}$ toiseen ja ratkaise $g$. | \\tfrac{l}{g}}$ toiseen potenssiin ja ratkaise $g$. |
| fy5-9/exercises/solutions.md | jaksonaika pienenee kertoimella $\sqrt{2}$, noin $0{,}71$-kertaiseksi. | jaksonaika jaetaan luvulla $\sqrt{2}$ eli lyhenee noin $0{,}71$-kertaiseksi. |
| fy5-9/exercises/exercises.json | Vastaa laatikkoon jousivakio. | Kirjoita vastauslaatikkoon jousivakio. |
| fy5-9/exercises/exercises.json | Vastaa laatikkoon kohdan a) tulos prosentteina. | Kirjoita vastauslaatikkoon a-kohdan tulos prosentteina. |
| fy5-9/exercises/exercises.json | Vastaa laatikkoon kohdan a) jousivakio. | Kirjoita vastauslaatikkoon a-kohdan jousivakio. |
| fy5-9/exercises/exercises.json | Vastaa laatikkoon kohdan b) suurin nopeus. | Kirjoita vastauslaatikkoon b-kohdan suurin nopeus. |
| fy5-9/exercises/solutions.md (2 kohtaa) | kevyimmästä mittauksesta laske | kevyimmän punnuksen mittauksesta laske |
| fy5-9/exercises/solutions.md | Raskaimmasta mittauksesta laske | Raskaimman punnuksen mittauksesta laske |
| fy5-10/kalvot.json | mikä muuttuu, mikä pysyy? | mikä muuttuu, mikä pysyy samana? |
| fy5-10/exercises/solutions.md | joten ne mahtuvat lähemmäs toisiaan. | joten ne ovat lähempänä toisiaan. |
| fy5-11/inquiry.json | Tilanne on aallot ja rako, ja aallonpituus | Tilanteena on *aallot ja rako*, ja aallonpituus |
| fy5-11/kalvot.json | Kun kumpaakin suoraa käännetään $90^\\circ$, | Kun sekä rintamaa että seinää kuvaavaa suoraa käännetään $90^\\circ$, |
| fy5-11/exercises/exercises.json | $3{,}2\\,\\text{s}$ kuluttua | $3{,}2\\,\\text{s}$:n kuluttua |
| fy5-11/exercises/solutions.md | jokainen mitattu aika on liian pitkä saman verran | jokainen mitattu aika on yhtä paljon liian pitkä |
| fy5-11/exercises/exercises.json | Kuvassa on aaltoaltaan pohja ylhäältä katsottuna: tasoaallot | Kuva esittää aaltoallasta ylhäältä katsottuna: tasoaallot |
| fy5-11/exercises/solutions.md | vuori on $2{,}0 \cdot 10^2$ kertaa FM-aallonpituuden levyinen, | vuori on $2{,}0 \cdot 10^2$ FM-radion aallonpituuden levyinen, |
| fy5-12/exercises/solutions.md | Matkaero on kahden lähteen etäisyyksien erotus pisteestä P. | Matkaero on niiden matkojen erotus, jotka aallot kulkevat lähteistä pisteeseen P. |
| fy5-12/exit-ticket.json | on lähteiden etäisyyksien erotus tarkastelupisteestä ja | on niiden matkojen erotus, jotka aallot kulkevat lähteistä tarkastelupisteeseen, ja |
| fy5-12/exercises/solutions.md | kun se on puolikkaan yli kokonaisen määrän, | kun se on puoli aallonpituutta suurempi kuin jokin kokonainen määrä aallonpituuksia, |
| fy5-12/exercises/solutions.md | matkaero on puolen aallonpituuden verran yli kokonaisen määrän, | matkaero on puoli aallonpituutta suurempi kuin jokin kokonainen määrä aallonpituuksia, |
| fy5-12/exercises/exercises.json | Anna b)-kohdan tulos | Anna b-kohdan tulos |
| fy5-12/exercises/exercises.json | Anna a)-kohdan tulos | Anna a-kohdan tulos |
| fy5-12/exercises/exercises.json (2 kohtaa) | Jos rivin luulee virheelliseksi, ajattelee, että | Jos luulit riviä virheelliseksi, ajattelit ehkä, että |
| fy5-14/kalvot.json | Lyhyt aallonpituus heijastuu pienistäkin kohteista. | Lyhytaaltoinen ääni heijastuu pienistäkin kohteista. |
| fy5-14/kalvot.json | Dopplerin ilmiöllä mitataan nopeuksia, esimerkiksi ultraäänilaite | Dopplerin ilmiön avulla mitataan nopeuksia, esimerkiksi ultraäänilaitteella |
| fy5-14/exercises/solutions.md | mikä korkeammasta äänestä on pakostakin totta | mikä pitää varmasti paikkansa korkeammasta äänestä |
| fy5-14/exercises/exercises.json | Kuulija seisoo aivan suoran tien vieressä ja mittaa | Kuulija seisoo suoran tien varressa, aivan tien reunassa, ja mittaa |
| fy5-14/exercises/exercises.json | "Sillan lähellä" | "Tallan lähellä" |
| fy5-14/exercises/solutions.md | Sillan lähellä kaikki | Tallan läheltä näpättäessä kaikki |
| fy5-14/exercises/exercises.json | keskeltä näpäytettäessä | keskeltä näpättäessä |
| fy5-14/exercises/solutions.md (2 kohtaa) | eskeltä näpäytettäessä | eskeltä näpättäessä |
| fy5-14/exercises/solutions.md | eikä näpäytys solmussa viritä niitä. | eivätkä ne synny, kun kieltä näpätään solmukohdasta. |
| fy5-15/inquiry.json | $4{,}0\\,\\text{m}$:ssä taso on $84{,}0\\,\\text{dB}$ ja $8{,}0\\,\\text{m}$:ssä | $4{,}0\\,\\text{m}$:n päässä taso on $84{,}0\\,\\text{dB}$ ja $8{,}0\\,\\text{m}$:n päässä |
| fy5-15/inquiry.json | \\tfrac{I_2}{I_1}$ paljaana lukuna | \\tfrac{I_2}{I_1}$ pelkkänä lukuna |
| fy5-15/exercises/solutions.md | suhde on paljas luku. | suhteella ei ole yksikköä. |
| fy5-15/exercises/solutions.md | $N$ on paljas luku ja intensiteetit yksikössä | luvulla $N$ ei ole yksikköä, ja intensiteetit ovat yksikössä |
| fy5-15/exercises/solutions.md | ja $n$ on paljas luku. | ja luvulla $n$ ei ole yksikköä. |
| fy5-16/exercises/solutions.md | minkä päätelmän kompressorin | mitä päätelmää kompressorin |
| fy5-17/exercises/solutions.md (2 kohtaa) | joten kulkuaikana se etenee kaksi kertaa syvyyden. | joten se etenee kulkuaikana matkan, joka on kaksi kertaa syvyys. |
| fy5-17/exercises/solutions.md | joten kulkuaikana ääni etenee kaksi kertaa etäisyyden. | joten ääni etenee kulkuaikana matkan, joka on kaksi kertaa etäisyys. |
| fy5-17/kalvot.json | Prosentit ovat tyypillisiä mallin arvoja kohtisuoralle tulolle. | Prosentit ovat tyypillisiä mallin arvoja, kun aalto osuu rajapintaan kohtisuorasti. |
| fy5-17/exercises/solutions.md | Suuri taajuus vaimenee kudoksessa nopeasti, | Suuritaajuinen ultraääni vaimenee kudoksessa nopeasti, |
| koe/tasks.json | arvot on laadittu esimerkiksi. | arvot on keksitty tätä tehtävää varten. |
| koe/tasks.json | "Mittaustulokset on laadittu esimerkiksi, eivätkä | "Mittaustulokset on keksitty tätä tehtävää varten, eivätkä |
| koe/tasks.json | taajuus on laadittu esimerkiksi; ne | taajuus on keksitty tätä tehtävää varten; ne |
| koe/tasks.json | Mittaustulokset on laadittu esimerkiksi tällaisesta kaikumittauksesta, eivätkä ne ole | Mittaustulokset on keksitty tätä tehtävää varten, eivätkä ne ole |
| koe/tasks.json | "Tilanne ja mittaustulokset on laadittu esimerkiksi. | "Tilanne ja mittaustulokset on keksitty tätä tehtävää varten. |
| koe/solutions.md | koska nollamatkan kulkemiseen kuluu nolla aikaa, | koska kuljettu matka on nolla, kun aika on nolla, |
| sovella/solutions.md | Kun yhtälö korotetaan toiseen, | Kun yhtälön molemmat puolet korotetaan toiseen potenssiin, |
| rutiinit/fy5-r-varahtelykuvaaja.json | myös $2\\pi$ korotetaan toiseen. | myös $2\\pi$ korotetaan toiseen potenssiin. |
| rutiinit/fy5-r-intensiteetti.json | säde korotetaan toiseen. | säde korotetaan toiseen potenssiin. |
| rutiinit/fy5-r-putoamiskiihtyvyys.json | Säde korotetaan toiseen: | Säde korotetaan toiseen potenssiin: |
| fy5-6/exercises/solutions.md | … % tarkkuudella | … %:n tarkkuudella |
| fy5-9/exercises/solutions.md | … % tarkkuudella | … %:n tarkkuudella |
| fy5-3/exercises/solutions.md | … % tarkkuudella | … %:n tarkkuudella |
| fy5-13/exercises/solutions.md | … % tarkkuudella | … %:n tarkkuudella |

### Englanti ja selkosuomi (sama epäselvyys tai asiavirhe)

| Tiedosto | Vanha | Uusi |
| --- | --- | --- |
| en/FY5/fy5-7/inquiry.json | Change only the period of the model and record at least the values $0.80\\,\\text{s}$ and $1.60\\,\\text{s}$. | Change only the period of the model. Record the number of complete cycles $N$ and the fit error $d$ at least for the periods $0.80\\,\\text{s}$ and $1.60\\,\\text{s}$. |
| fi-easy/FY5/fy5-7/inquiry.json | Muuta vain mallin jaksonaikaa ja kirjaa ainakin arvot $0{,}80\\,\\text{s}$ ja $1{,}60\\,\\text{s}$. | Muuta vain mallin jaksonaikaa. Kirjaa täysien värähdysten määrä $N$ ja sovitusvirhe $d$ ainakin jaksonajoilla $0{,}80\\,\\text{s}$ ja $1{,}60\\,\\text{s}$. |
| en/FY5/fy5-10/inquiry.json | Record the measurement. Then change the kind of wave to longitudinal, start again and record again. | Record the distance the wave has travelled and the greatest displacement of the point $P$. Then change the kind of wave to longitudinal, start again and record the same readings. |
| fi-easy/FY5/fy5-10/inquiry.json | Kirjaa mittaus. Vaihda sitten aallon lajiksi pitkittäinen, käynnistä uudelleen ja kirjaa taas. | Kirjaa aallon etenemä matka ja kohdan $P$ suurin poikkeama. Vaihda sitten aallon lajiksi pitkittäinen, käynnistä uudelleen ja kirjaa samat lukemat. |
| fi-easy/FY5/fy5-5/exercises/exercises.json | minkä muotoinen kuvaajan $F$ suhteessa $\\tfrac{1}{r^2}$ pitäisi olla. | minkä muotoinen kuvaajan pitäisi olla, kun $F$ esitetään suureen $\\tfrac{1}{r^2}$ funktiona. |
| fi-easy/FY5/fy5-5/exercises/solutions.md | ja kuvaajan $F$ suhteessa $\tfrac{1}{r^2}$ muoto | ja kuvaajan muoto, kun $F$ esitetään suureen $\tfrac{1}{r^2}$ funktiona |
| fi-easy/FY5/fy5-5/exercises/solutions.md | kuvaajan $F$ suhteessa $\tfrac{1}{r^2}$ pitäisi olla suora, | voiman $F$ kuvaajan suureen $\tfrac{1}{r^2}$ funktiona pitäisi olla suora, |
| fi-easy/FY5/fy5-5/exercises/solutions.md | Jos piirretään $g$ suhteessa $\tfrac{1}{(R + h)^2}$, | Jos $g$ piirretään suureen $\tfrac{1}{(R + h)^2}$ funktiona, |
| fi-easy/FY5/fy5-6/lesson.md | satelliitin nopeus on juuri sen radan säteen ympyräradan nopeus, | satelliitin nopeus on juuri se, jonka ympyrärata tällä etäisyydellä vaatii, |
| fi-easy/FY5/fy5-6/exit-ticket.json | jos satelliitin nopeus ei ole sen radan ympyräradan nopeus. | jos satelliitin nopeus ei ole se, jonka ympyrärata tällä etäisyydellä vaatii. |
| fi-easy/FY5/fy5-6/exercises/solutions.md | Keskipakovoima ei vaikuta | Keskipakoisvoima ei vaikuta |
| fi-easy/FY5/fy5-6/exercises/exercises.json | vetävä keskipakovoima | vetävä keskipakoisvoima |
| fi-easy/FY5/fy5-9/inquiry.json | Kankaan alla oleva palkki | Kuvan alla oleva palkki |
| en/FY5/fy5-9/inquiry.json | The bar under the canvas | The bar under the picture |
| fi-easy/FY5/fy5-14/exercises/exercises.json | Kitaransoittaja näpäyttää | Kitaransoittaja näppää |
| fi-easy/FY5/fy5-14/exercises/exercises.json | aivan sillan läheltä | aivan tallan läheltä |
| fi-easy/FY5/fy5-14/exercises/exercises.json | "Sillan lähellä" | "Tallan lähellä" |
| fi-easy/FY5/fy5-14/exercises/exercises.json | keskeltä näpäytettäessä | keskeltä näpättäessä |
| fi-easy/FY5/fy5-14/exercises/solutions.md (2 kohtaa) | eskeltä näpäytettäessä | eskeltä näpättäessä |
| fi-easy/FY5/fy5-14/exercises/solutions.md | Sillan lähellä kaikki | Tallan läheltä näpättäessä kaikki |
| fi-easy/FY5/fy5-16/exercises/solutions.md | Pudotus $60\,\text{dB}$ vaatii yhtä monta kertaa pidemmän ajan kuin mitattu lasku on pienempi. | Mitattu aika kerrotaan luvulla. Se kertoo, kuinka moninkertainen $60\,\text{dB}$:n lasku on mitattuun laskuun verrattuna. |
| en/FY5/fy5-16/exercises/solutions.md | a fall of $60\,\text{dB}$ takes as many times longer as the measured fall is smaller. | the measured time is multiplied by the number that tells how many times greater a fall of $60\,\text{dB}$ is than the measured fall. |
| fi-easy/FY5/koe/tasks.json | Puolittuminen pätee jatkuvasti myös askelten osille. Samaa | Sääntöä voi käyttää myös silloin, kun nousu ei ole $3\\,\\text{dB}$:n monikerta. Samaa |
| en/FY5/koe/tasks.json | The halving holds continuously also for parts of a step, and in the task the same rule | The rule can also be used when the increase is not a multiple of $3\\,\\text{dB}$, and in the task the same rule |
| en/FY5/koe/solutions.md | the measured $l$ differs from it by an addition. | the measured $l$ is shorter than it by the radius of the ball. |

### Yhtenäistykset ja katselmoijien parannukset

"Oppilas" -> "opiskelija" 111 kohdassa (suomi ja selkosuomi). Kriteerit ovat menneessä muodossa (56 riviä, luettelo tiedostossa `muutokset.json`). Muut:

| Tiedosto | Vanha | Uusi |
| --- | --- | --- |
| fi/FY5/fy5-8/exercises/exercises.json | missä potenssissa venymä on. Yksi neliö näyttää jääneen pois. | missä potenssissa venymä on. Venymän korotus toiseen potenssiin näyttää jääneen pois. |
| fi/FY5/fy5-9/exercises/exercises.json | onko siinä kaikki kertoimet mukana? | ovatko siinä kaikki kertoimet mukana? |
| fi/FY5/fy5-1/inquiry.json | Kuvaajassa sama rajakäyrä erottaa onnistuneet ja epäonnistuneet yritykset, koska aukeaminen riippuu vain tulosta $Fr$. | Kuvaajassa saman mutterin onnistuneet ja epäonnistuneet yritykset erottaa sama momentin raja-arvo, koska aukeaminen riippuu vain tulosta $Fr$. |
| fi/FY5/fy5-2/inquiry.json | Yläreunan paikka ei ratkaise. | Yläosan paikka ei ratkaise. |
| fi/FY5/fy5-2/lesson.md | että kaksi tukea kantaa aina kumpikin puolet painosta tai | että kumpikin kahdesta tuesta kantaa aina puolet painosta tai |
| fi/FY5/fy5-7/inquiry.json | käyrän huiput ja pohjat ovat kaksi kertaa niin kaukana tasapainoasemasta kuin pisteiden. | käyrän huiput ja pohjat ovat kaksi kertaa niin kaukana tasapainoasemasta kuin mittauspisteiden huiput ja pohjat. |
| fi/FY5/fy5-13/inquiry.json | joka on kaksinkertainen kuten kielellä. | eli kaksinkertainen perustaajuus kuten kielellä. |
| fi/FY5/fy5-6/exercises/solutions.md | on noin $17$-kertainen, joten | on noin $17$-kertainen tähän verrattuna, joten |
| fi/FY5/fy5-10/exercises/exercises.json | joten kun taajuus on pieni, aallonpituus on suuri, ja matalan äänen aallonpituus on suuri. | joten kun taajuus on pieni, aallonpituus on suuri. Siksi matalan äänen aallonpituus on suurempi kuin korkean. |
| fi/FY5/fy5-15/exercises/exercises.json | 12{,}6$-kertainen, noin | 12{,}6$-kertainen siihen verrattuna, noin |
| fi/FY5/fy5-16/exercises/exercises.json | kummallakin kerralla yhtä pitkän ajan kuluttua taputuksesta. | kummallakin kerralla samoina hetkinä taputuksen jälkeen. |
| fi-easy/FY5/fy5-16/exercises/solutions.md | Se kertoo, kuinka moninkertainen | Luku ilmoittaa, kuinka moninkertainen |
| fi-easy/FY5/fy5-14/exercises/solutions.md | Näpäytys solmussa ei saa niitä värähtelemään | Kun kieltä näpätään solmukohdasta, ne eivät ala värähdellä |
| fi/FY5/fy5-3/inquiry.json | Selitä ja siirrä | Selitä ja sovella |
| fi/FY5/fy5-15/inquiry.json | Selitä ja siirrä | Selitä ja sovella |
| fi/FY5/fy5-15/exercises/solutions.md | ihanteellisen | ideaalisen |
| fi-easy/FY5/fy5-3/inquiry.json | Selitä ja siirrä | Selitä ja sovella |
| fi-easy/FY5/fy5-15/inquiry.json | Selitä ja siirrä | Selitä ja sovella |
| fi-easy/FY5/fy5-15/exercises/solutions.md | ihanteellisen | ideaalisen |
| fi/FY5/fy5-3/exercises/exercises.json | Arvo löytyy MAFY-taulukon kohdasta *Aurinkokunta*. | Arvo löytyy MAFY-taulukosta *Aurinkokunta*. |
| fi/FY5/fy5-6/exercises/exercises.json | Arvo löytyy MAFY-taulukon kohdasta *Aurinkokunta*. | Arvo löytyy MAFY-taulukosta *Aurinkokunta*. |
| fi/FY5/fy5-9/exercises/exercises.json | Arvo löytyy MAFY-taulukon kohdasta *Aurinkokunta*. | Arvo löytyy MAFY-taulukosta *Aurinkokunta*. |
| fi/FY5/fy5-17/exercises/exercises.json | Arvo löytyy MAFY-taulukon kohdasta *Aaltoliike*, taulukosta *Äänen nopeuksia eri väliaineissa*. | Arvo löytyy MAFY-taulukosta *Äänen nopeuksia eri väliaineissa* (kohta *Aaltoliike*). |
| fi/FY5/fy5-13/exercises/exercises.json | Arvot löytyvät MAFY-taulukon kohdasta *Aaltoliike*, taulukosta *Äänen nopeuksia eri väliaineissa*. | Arvot löytyvät MAFY-taulukosta *Äänen nopeuksia eri väliaineissa* (kohta *Aaltoliike*). |
| fi/FY5/fy5-10/exercises/exercises.json | Äänen nopeus löytyy MAFY-taulukoiden kohdasta *Äänen nopeuksia | Äänen nopeus löytyy MAFY-taulukosta *Äänen nopeuksia |
| fi-easy/FY5/fy5-3/exercises/solutions.md | $\pm 4\,\%$ tarkkuudella | $\pm 4\,\%$:n tarkkuudella |
| fi-easy/FY5/fy5-6/exercises/solutions.md | $\pm 4\,\%$ tarkkuudella | $\pm 4\,\%$:n tarkkuudella |
| fi-easy/FY5/fy5-9/exercises/solutions.md | $\pm 4\,\%$ tarkkuudella | $\pm 4\,\%$:n tarkkuudella |
| fi-easy/FY5/fy5-13/exercises/solutions.md | $\pm 4\,\%$ tarkkuudella | $\pm 4\,\%$:n tarkkuudella |
| fi-easy/FY5/fy5-17/exercises/solutions.md | $\pm 4\,\%$ tarkkuudella | $\pm 4\,\%$:n tarkkuudella |
| fi/FY5/koe/tasks.json | miksi pylväs ei antanut kaikua. | miksi pylväästä ei kuulunut kaikua. |
| fi/FY5/koe/tasks.json | Kuinka pitkässä ajassa järjestyksenvalvojalle kertyisi lavan edessä ilman kuulonsuojaimia vertailuannos? | Kuinka pitkässä ajassa vertailuannos kertyisi järjestyksenvalvojalle lavan edessä ilman kuulonsuojaimia? |
| fi/FY5/sovella/solutions.md | vain sen verran, että vaijeri voi kääntää sitä. | vain sen verran, että vaijeri voi kääntää sen liikesuuntaa. |
| fi/FY5/rutiinit/fy5-r-jarjistys.json | ja hitaampi S-aalto myöhästyy. | ja hitaampi S-aalto saapuu myöhemmin. |
| fi/FY5/fy5-14/exercises/solutions.md | on alle noin $3$ (raja on $\sqrt{10} \approx 3{,}2$, luku | on pienempi kuin raja, joka on noin $3$ ($\sqrt{10} \approx 3{,}2$; luku |
| fi/FY5/fy5-9/exercises/solutions.md | oppitunnin taulukossa | luvun taulukossa |
| fi/FY5/koe/solutions.md | miksi kapea pylväs ei antanut kaikua | miksi kapeasta pylväästä ei kuulunut kaikua |
| fi/FY5/fy5-1/inquiry.json | Kuvaajassa saman mutterin onnistuneet ja epäonnistuneet yritykset erottaa sama momentin raja-arvo, koska | Kuvaajassa yksi momentin raja-arvo erottaa mutterin onnistuneet ja epäonnistuneet yritykset, koska |
| fi/FY5/fy5-9/inquiry.json | kerroin, mitä yhtä suuretta muutin ja | kerroin, minkä yhden suureen arvoa muutin ja |
| fi/FY5/fy5-6/inquiry.json | Kirjoitin omista lukemistani ympyräradan nopeuden, noin | Kirjoitin omien lukemieni perusteella ympyräradan nopeuden, noin |
| fi/FY5/fy5-9/exercises/exercises.json | Yksi neliö näyttää jääneen pois | Amplitudin korotus toiseen potenssiin näyttää jääneen pois |
| fi/FY5/fy5-4/inquiry.json | Auto ja nuolet on piirretty selvyyden vuoksi liian suuriksi rataan verrattuna, ja | Auto ja nuolet on selvyyden vuoksi piirretty suurennettuina rataan nähden, ja |
| fi/FY5/fy5-1/inquiry.json | Kuvaajassa yksi momentin raja-arvo erottaa mutterin onnistuneet ja epäonnistuneet yritykset, koska | Kuvaajassa yksi momentin raja-arvo erottaa saman mutterin onnistuneet ja epäonnistuneet avausyritykset, koska |
| fi/FY5/fy5-6/lesson.md | ja lautasantenni tarvitsee suunnata siihen vain kerran. | ja riittää, että lautasantenni suunnataan siihen kerran. |
| fi/FY5/fy5-8/lesson.md | Auton jousituksen jousella jousivakio voi olla kymmeniä kilonewtoneita metriä kohti, lelun jousella vain | Auton jousituksessa jousivakio voi olla kymmeniä kilonewtoneita metriä kohti, lelun jousessa vain |
| fi/FY5/fy5-9/inquiry.json | jaksonajan epävarmuus, kun sitä verrataan kymmenen jakson mittaukseen? | jaksonajan epävarmuus verrattuna kymmenen jakson mittauksesta saatavan jaksonajan epävarmuuteen? |
| fi/FY5/fy5-10/inquiry.json | joten aallonpituuden lukema riittää. | joten riittää, että luet aallonpituuden lukeman. |
| fi/FY5/fy5-11/lesson.md | Kun sekä rintamaa että seinää kuvaavaa suoraa käännetään | Kun rintamaa ja seinää kuvaavia suoria käännetään |
| fi/FY5/fy5-11/kalvot.json | Kun sekä rintamaa että seinää kuvaavaa suoraa käännetään | Kun rintamaa ja seinää kuvaavia suoria käännetään |
| fi/FY5/fy5-5/exercises/solutions.md | Kuun kiihtyvyys on Maan kiihtyvyyttä noin $81$-kertainen, koska sama voima vaikuttaa kappaleeseen, jonka massa on noin $81$. osa Maan massasta (Maan | Kuun kiihtyvyys on noin $81$-kertainen Maan kiihtyvyyteen verrattuna, koska sama voima vaikuttaa kappaleeseen, jonka massa on paljon pienempi (Maan |
| fi/FY5/fy5-17/exercises/solutions.md | Syvyys on $80$. osa syvän meren syvyydestä, joten syvän meren nopeus pitäisi jakaa noin luvulla $\sqrt{80} \approx 9$: | Valtameren syvyys on $80$-kertainen tämän kohdan syvyyteen verrattuna, joten aallon nopeus on valtamerellä noin $\sqrt{80} \approx 9$-kertainen: |
| fi/FY5/fy5-17/exercises/solutions.md | Osuuden 3 pituus on $15$. osa osuuden 1 pituudesta, mutta nopeus osuudella 3 on vain $22{,}15\,\text{m/s}$ eli noin $9$. osa nopeudesta $198{,}1\,\text{m/s}$. | Osuuden 1 pituus on $15$-kertainen osuuden 3 pituuteen verrattuna, mutta nopeus vain noin $9$-kertainen ($198{,}1\,\text{m/s}$ ja $22{,}15\,\text{m/s}$). |
| fi/FY5/fy5-16/inquiry.json | Avustajan kohdalla intensiteetti on vain $16$. osa, joten aika on $16  | Intensiteetti on siellä $16$-kertainen avustajan kohtaan verrattuna, joten avustajan aika on $16  |
| fi/FY5/fy5-8/exercises/solutions.md | kautta, joissa suora kulkee ruudukon viivojen risteyskohdan kautta. | kautta. Ne ovat ruudukon viivojen risteyskohdissa. |
| fi/FY5/fy5-15/exercises/exercises.json | Pallon ala on $4\\pi \\approx 12{,}6$-kertainen siihen verrattuna, noin $1260\\,\\text{m}^2$. | Pallon oikea ala on noin $1260\\,\\text{m}^2$ eli $4\\pi \\approx 12{,}6$-kertainen tähän väärään alaan verrattuna. |
| fi/FY5/fy5-2/exercises/exercises.json | Tuelle etsittiin kohta $x$, jossa | Mitalta etsittiin tuen kohta $x$, jossa |
| fi/FY5/fy5-6/exercises/exercises.json | Toisen radan säde on komeetan pienin etäisyys ja toisen radan säde komeetan suurin etäisyys. | Yhden radan säde on komeetan pienin etäisyys Auringosta ja toisen suurin. |
| fi/FY5/fy5-11/exercises/solutions.md | $\lambda$ saadaan metreinä, ja $1\,\text{m} = 100\,\text{cm}$, jotta sitä voi verrata rakojen leveyksiin. | $\lambda$ saadaan metreinä. Se muunnetaan senttimetreiksi ($1\,\text{m} = 100\,\text{cm}$), jotta sitä voi verrata rakojen leveyksiin. |
| fi/FY5/fy5-15/exercises/exercises.json | vain kerran, ei kummastakin koneesta erikseen. | vain kerran, ei erikseen kummankin koneen takia. |
| fi/FY5/koe/solutions.md | ja puolittuminen pätee jatkuvasti, joten askelten määrä $n$ voi olla myös murtoluku. | ja sääntöä voi käyttää myös silloin, kun nousu ei ole kolmen desibelin monikerta, joten askelten määrä $n$ voi olla myös murtoluku. |
| fi-easy/FY5/fy5-6/lesson.md | jonka ympyrärata tällä etäisyydellä vaatii, jolloin etäisyys keskipisteestä pysyy vakiona. | jonka ympyrärata tällä etäisyydellä vaatii. Silloin etäisyys keskipisteestä pysyy vakiona. |
| en/FY5/fy5-5/exercises/solutions.md | acts on a body about $81$ times lighter (the mass | acts on a much lighter body (the mass |
| fi/FY5/fy5-17/exercises/solutions.md | Kulkuaika $903\,\text{s}$ on siksi | Osuuden 3 kulkuaika $903\,\text{s}$ on siksi |

### B 1220: opettajan hyväksymät 12 kohtaa ja sama asia muualla

| Tiedosto | Vanha | Uusi |
| --- | --- | --- |
| fi/FY5/fy5-3/inquiry.json | jotta näet, riippuuko lähtösuunta katkaisukohdasta vai säteestä; | jotta näet, riippuuko kulma $\alpha$ katkaisukohdasta tai säteestä; |
| fi-easy/FY5/fy5-3/inquiry.json | riippuuko lähtösuunta katkaisukohdasta vai säteestä. | riippuuko kulma $\alpha$ katkaisukohdasta tai säteestä. |
| en/FY5/fy5-3/inquiry.json | whether the direction of departure depends on the cutting point or on the radius; | whether the angle $\alpha$ depends on the cutting point or on the radius; |
| fi/FY5/fy5-3/inquiry.json | Kiihtyvyys tarkoittaa nopeuden muutosta, ja nopeus muuttuu | Kiihtyvyys kertoo, kuinka nopeasti nopeus muuttuu, ja nopeus muuttuu |
| fi-easy/FY5/fy5-3/inquiry.json | Kiihtyvyys tarkoittaa nopeuden muutosta. Nopeus | Kiihtyvyys kertoo, kuinka nopeasti nopeus muuttuu. Nopeus |
| en/FY5/fy5-3/inquiry.json | Acceleration means a change of velocity, and the velocity | Acceleration tells how quickly the velocity changes, and the velocity |
| fi/FY5/fy5-3/lesson.md | Kiihtyvyys tarkoittaa nopeuden muutosta, ei pelkästään vauhdin muutosta. | Kiihtyvyys kertoo, kuinka nopeasti nopeus muuttuu, eikä nopeuden muutos tarkoita pelkästään vauhdin muutosta. |
| fi-easy/FY5/fy5-3/lesson.md | Kiihtyvyys tarkoittaa nopeuden muutosta. Se ei tarkoita pelkästään vauhdin muutosta. | Kiihtyvyys kertoo, kuinka nopeasti nopeus muuttuu. Nopeuden muutos ei tarkoita pelkästään vauhdin muutosta. |
| en/FY5/fy5-3/lesson.md | Acceleration means a change of velocity, not only a change of speed. | Acceleration tells how quickly the velocity changes, and a change of velocity does not mean only a change of speed. |
| fi/FY5/fy5-5/inquiry.json | Hyvin pieni voima tai kiihtyvyys piirretään lyhimpänä nuolena. | Hyvin pienelläkin voimalla tai kiihtyvyydellä on näkyvä nuoli, mutta sen pituus ei silloin ole mittakaavassa. |
| fi-easy/FY5/fy5-5/inquiry.json | Hyvin pieni voima tai kiihtyvyys piirretään lyhimpänä nuolena. | Myös hyvin pienellä voimalla tai kiihtyvyydellä on näkyvä nuoli. Sen pituus ei silloin ole mittakaavassa. |
| en/FY5/fy5-5/inquiry.json | A very small force or acceleration is drawn as the shortest arrow. | Even a very small force or acceleration has a visible arrow, but its length is then not to scale. |
| fi/FY5/fy5-6/lesson.md | **Painottomuus on tuettomuutta ja yhteistä vapaata putoamista: | **Painottomuus tarkoittaa, että kappaletta ei tue mikään ja se putoaa vapaasti yhdessä ympäristönsä kanssa: |
| fi/FY5/fy5-6/lesson.md | - Painottomuus on tuettomuutta ja yhteistä vapaata putoamista: | - Painottomuus tarkoittaa, että kappaletta ei tue mikään ja se putoaa vapaasti yhdessä ympäristönsä kanssa: |
| fi/FY5/fy5-6/kalvot.json | **Painottomuus** on tuettomuutta ja yhteistä vapaata putoamista. | **Painottomuus** tarkoittaa, että kappaletta ei tue mikään ja se putoaa vapaasti yhdessä ympäristönsä kanssa. |
| en/FY5/fy5-6/kalvot.json | **Weightlessness** means having no support and falling freely together. | **Weightlessness** means that nothing supports the body and it falls freely together with its surroundings. |
| fi/FY5/fy5-11/exercises/exercises.json | ei kulje vuoren ohi. | ei taivu vuoren taakse. |
| fi-easy/FY5/fy5-11/exercises/exercises.json | ei kulje vuoren ohi. | ei taivu vuoren taakse. |
| en/FY5/fy5-11/exercises/exercises.json | does not pass the mountain. | does not bend behind the mountain. |
| fi/FY5/fy5-16/lesson.md | ei saa ylittää kuulonsuojaimet huomioiden. | ei saa ylittää, kun kuulonsuojainten vaimennus otetaan huomioon. |
| fi-easy/FY5/fy5-16/lesson.md | ei saa ylittää, kun kuulonsuojaimet otetaan huomioon. | ei saa ylittää, kun kuulonsuojainten vaimennus otetaan huomioon. |
| en/FY5/fy5-16/lesson.md | , with hearing protectors taken into account, must not be exceeded. |  must not be exceeded when the attenuation of the hearing protectors is taken into account. |
| fi/FY5/fy5-16/exercises/exercises.json | Intensiteetti pienenee etäisyyden neliössä. | Intensiteetti on kääntäen verrannollinen etäisyyden neliöön. |
| fi-easy/FY5/fy5-16/exercises/exercises.json | Intensiteetti pienenee etäisyyden neliössä. | Intensiteetti on kääntäen verrannollinen etäisyyden neliöön. |
| en/FY5/fy5-16/exercises/exercises.json | Intensity falls with the square of the distance. | Intensity is inversely proportional to the square of the distance. |
| fi/FY5/fy5-15/exercises/exercises.json | Intensiteetti heikkenee etäisyyden neliössä. | Intensiteetti on kääntäen verrannollinen etäisyyden neliöön. |
| fi-easy/FY5/fy5-15/exercises/exercises.json | Intensiteetti pienenee etäisyyden neliössä. | Intensiteetti on kääntäen verrannollinen etäisyyden neliöön. |
| en/FY5/fy5-15/exercises/exercises.json | Intensity falls with the square of the distance. | Intensity is inversely proportional to the square of the distance. |
| fi/FY5/fy5-16/exercises/exercises.json | Mitä siitä aineiston mukaan seuraa työpaikalla? | Mitä työpaikalla on aineiston mukaan tehtävä, kun altistus saavuttaa tai ylittää sen? |
| fi-easy/FY5/fy5-16/exercises/exercises.json | Mitä siitä aineiston mukaan seuraa työpaikalla? | Mitä työpaikalla on aineiston mukaan tehtävä, kun altistus on yhtä suuri kuin se tai suurempi? |
| en/FY5/fy5-16/exercises/exercises.json | What follows from it at a workplace according to the source, and where | According to the source, what must be done at a workplace when the exposure reaches or exceeds it, and where |
| fi/FY5/fy5-16/exercises/solutions.md | kaksi merkitsevää numeroa kuten vaimennuksessa ja kestossa. | kaksi merkitsevää numeroa, koska tasot on annettu kokonaisina desibeleinä. |
| fi-easy/FY5/fy5-16/exercises/solutions.md | kaksi merkitsevää numeroa kuten vaimennuksessa ja kestossa. | kaksi merkitsevää numeroa, koska tasot on annettu kokonaisina desibeleinä. |
| en/FY5/fy5-16/exercises/solutions.md | two significant figures as in the attenuation and the duration. | two significant figures because the levels are given in whole decibels. |
| fi/FY5/koe/tasks.json | Mitä tulokset kertovat sopivasta etäisyydestä? | Millainen etäisyys mittaukseen kannattaa tulosten perusteella valita? Perustele. |
| fi-easy/FY5/koe/tasks.json | Mitä tulokset kertovat sopivasta etäisyydestä? | Millainen etäisyys mittaukseen kannattaa tulosten perusteella valita? Perustele. |
| en/FY5/koe/tasks.json | What do the results tell about a suitable distance? | On the basis of the results, what kind of distance should be chosen for the measurement? Justify your answer. |
| fi/FY5/sovella/tasks.json | Onko kallistumisella merkitystä? | Onko kallistumisella merkitystä nostotyön kannalta? Perustele. |
| fi-easy/FY5/sovella/tasks.json | Onko kallistumisella merkitystä? | Onko kallistumisella merkitystä nostotyön kannalta? Perustele. |
| en/FY5/sovella/tasks.json | Does the tilt matter? | Does the tilt matter for the lifting work? Justify your answer. |
| fi/FY5/sovella/tasks.json | Kirjoitin, onko kallistumisella merkitystä, ja | Kirjoitin, onko kallistumisella merkitystä nostotyön kannalta, ja |
| fi-easy/FY5/sovella/tasks.json | Kirjoitin, onko kallistumisella merkitystä. Käytin | Kirjoitin, onko kallistumisella merkitystä nostotyön kannalta. Käytin |
| en/FY5/sovella/tasks.json | I wrote whether the tilt matters and | I wrote whether the tilt matters for the lifting work and |
| fi/FY5/rutiinit/fy5-r-melualtistus.json | Kuinka pitkä on vertailuaika tällä melutasolla? | Kuinka pitkä on vertailuaika eli aika, jossa altistus saavuttaa ylemmän toiminta-arvon tällä melutasolla? |
| fi-easy/FY5/rutiinit/fy5-r-melualtistus.json | Kuinka pitkä on vertailuaika, eli missä ajassa sama annos kertyy? | Vertailuaika on aika, jossa altistus saavuttaa ylemmän toiminta-arvon. Kuinka pitkä se on tällä melutasolla? |
| en/FY5/rutiinit/fy5-r-melualtistus.json | What is the reference exposure time at this noise level? | What is the reference exposure time, that is, the time in which the exposure reaches the upper action value at this noise level? |
| fi/FY5/koe/tasks.json | Kirjoitin, että pitkä etäisyys pienentää suhteellista epävarmuutta, mutta heikko kaiku erottuu huonommin taustamelusta, mikä rajoittaa etäisyyttä. | Kirjoitin, että kannattaa valita pitkä etäisyys, koska se pienentää suhteellista epävarmuutta, mutta niin, että heikko kaiku erottuu vielä taustamelusta. |
| fi-easy/FY5/koe/tasks.json | Kirjoitin, että pitkä etäisyys pienentää suhteellista epävarmuutta. Heikko kaiku kuitenkin erottuu huonommin taustamelusta, joten etäisyyttä ei voi kasvattaa rajattomasti. | Kirjoitin, että kannattaa valita pitkä etäisyys, koska se pienentää suhteellista epävarmuutta. Heikon kaiun pitää kuitenkin vielä erottua taustamelusta. |
| en/FY5/koe/tasks.json | I wrote that a long distance reduces the relative uncertainty, but a weak echo stands out less from the noise, which limits the distance. | I wrote that a long distance should be chosen because it reduces the relative uncertainty, but the weak echo must still stand out from the background noise. |

## Kymmenen tärkeintä

| # | Id | Nyt | Ehdotus | Miksi tärkeä |
| --- | --- | --- | --- | --- |
| 1 | fy5-7/27 (A) | joten varjo on yhtä suuri kuin napin korkeus akselin tasosta. | joten varjon etäisyys keskikohdasta on yhtä suuri kuin napin korkeus akselin tasosta. | Virke vertaa varjoa korkeuteen, vaikka tarkoitetaan varjon etäisyyttä keskikohdasta. |
| 2 | fy5-10/7 (A) | Kirjaa mittaus. Vaihda sitten aallon lajiksi pitkittäinen, käynnistä uudelleen ja kirjaa taas. | Kirjaa aallon etenemä matka ja kohdan $P$ suurin poikkeama. Vaihda sitten aallon lajiksi pitkittäinen, käynnistä uudelleen ja kirjaa samat lukemat. | Koeohje ei kerro, mitkä lukemat kirjataan. |
| 3 | fy5-14/4 (A) | Jos sinulla ei ole mikrofonia, käytä tätä keksittyä esimerkkiaineistoa: $440\,\text{Hz}$:n äänirauta, yksi piikki $440\,\text{Hz}$; sama sävel laulettuna, piikit $440$, $880$, $1320$ ja $1760\,\text{Hz}$, joiden voimakkuudet ovat suhteessa $1{,}0 : 0{,}6 : 0{,}4 : 0{,}2$. Muuten mittaa ainakin kaksi ääntä, esimerkiksi äänirauta ja oma äänesi samalla sävelellä. Kirjaa kummastakin | Mittaa ainakin kaksi ääntä, esimerkiksi ääniraudan ääni ja oma äänesi samalla sävelellä. Jos sinulla ei ole mikrofonia, käytä tätä keksittyä esimerkkiaineistoa: $440\,\text{Hz}$:n ääniraudan spektrissä on yksi piikki $440\,\text{Hz}$:n kohdalla. Samalla sävelellä lauletun äänen spektrissä on piikit $440$, $880$, $1320$ ja $1760\,\text{Hz}$:n kohdalla, ja niiden voimakkuudet ovat suhteessa $1{,}0 : 0{,}6 : 0{,}4 : 0{,}2$. Kirjaa kummastakin äänestä | Varsinainen tehtävä tulee vasta poikkeuksen jälkeen. |
| 4 | fy5-16/32 (A) | Kuinka monta prosenttia annos on vertailuannoksesta, ja jääkö annos vertailuannoksen alle, jos kuulija siirtyy etäisyydelle $16\,\text{m}$ ja pitää tulpat siellä edelleen korvissaan? | Kuinka monta prosenttia annos on vertailuannoksesta, jos kuulija pysyy paikallaan ja käyttää tulppia? Jääkö annos vertailuannoksen alle, jos hän onkin koko konsertin ajan etäisyydellä $16\,\text{m}$ tulpat korvissaan? | Yhdessä kysymyksessä on kaksi eri tilannetta sekaisin. |
| 5 | fy5-14/20 (A) | Mitä kuulija kuulee sireenin äänenkorkeudelle ambulanssin lähestyessä? | Millaisena kuulija kuulee sireenin äänenkorkeuden ambulanssin lähestyessä? | Kysymys on kieliopin vastainen. |
| 6 | koe/11 (A) | Puolittuminen pätee jatkuvasti myös askelten osille, ja tehtävässä samaa sääntöä käytetään korvalle tulevaan tasoon kuulonsuojainten alla. | Sääntöä voi käyttää myös silloin, kun nousu ei ole $3\,\text{dB}$:n monikerta. Kun kuulonsuojaimet ovat käytössä, sääntöä sovelletaan korvalle tulevaan tasoon. | Kokeen ohje, jota opiskelija ei ymmärrä. |
| 7 | fy5-6/19 (A) | Kuinka monta kertaa suurempi olisi ympyräradan ratanopeus pienimmällä etäisyydellä kuin suurimmalla, jos kappale kiertäisi Aurinkoa ympyrärataa, jonka säde on kyseinen etäisyys? | Ajattele kahta kappaletta, jotka kiertävät Aurinkoa ympyrärataa. Toisen radan säde on komeetan pienin etäisyys ja toisen radan säde komeetan suurin etäisyys. Kuinka moninkertainen lähempänä kiertävän kappaleen ratanopeus on kauempana kiertävän ratanopeuteen verrattuna? | Ehto tulee vasta lopussa, ja "kertaa suurempi" on monitulkintainen. |
| 8 | fy5-2/16 (A) | Kuinka kauas lankun vasemmasta päästä maalari voi kävellä oikeanpuoleisen pukin yli ennen kuin lankku alkaa kaatua? | Maalari kävelee lankkua pitkin oikealle. Kuinka kaukana lankun vasemmasta päästä hän on, kun lankku alkaa kaatua oikeanpuoleisen pukin yli? | Yhdessä kysymyksessä on kaksi vertailukohtaa. |
| 9 | fy5-5/13 (A) | kerro, minkä muotoinen kuvaajan $F$ suhteessa $\tfrac{1}{r^2}$ pitäisi olla. | kerro, minkä muotoinen kuvaajan pitäisi olla, kun $F$ esitetään suureen $\tfrac{1}{r^2}$ funktiona. | Pyynnöltä puuttuu lauserakenne. |
| 10 | sovella/10 (A) | Arvioi d-kohdan mallin oletuksia kirkossa. | Arvioi, miten hyvin d-kohdan mallin oletukset toteutuvat kirkossa. | Pyyntö ei kerro, mitä pitää arvioida. |

## Toistuvat asiat

- **"n kertaa suurempi/pienempi/kauempana"**: korjausehdotus on joka kohdassa muotoa "n kertaa niin suuri", "n-kertainen" tai murto-osa.
- **Vastaus tekijänä** ("Vastaus kertoo, että…"): osa luvuista käyttää jo muotoa "Kerroin". Ehdotukset yhtenäistävät arviointiperusteet siihen.
- **Yksikön jälkeen puuttuu genetiivi** ("2,0 s kuluttua" → "2,0 s:n kuluttua").
- **Vihje "Yksi neliö näyttää jääneen pois"** toistuu luvuissa 4 ja 5. Opettaja on hyväksynyt vihjeet sanasta sanaan (B 593), joten ne ovat luokassa B.

Rutiinitehtävissä sama lause voi olla monessa aineistorivissä; kohtien määrä on merkitty paikkaan.

## Määrät ja tarvittavat katselmoinnit luvuittain

| Luku | A | B | Muuttuvat tiedostot | Katselmoinnit |
| --- | --- | --- | --- | --- |
| fy5-1 | 27 | 1 | inquiry.json (15), exercises/exercises.json (3), exercises/solutions.md (9), kalvot.json (1) | oppitunti + tehtäväsarja: kaikki kolme, delta |
| fy5-2 | 27 | 0 | inquiry.json (3), lesson.md (5), exercises/exercises.json (10), exercises/solutions.md (7), exit-ticket.json (1), kalvot.json (1) | oppitunti + tehtäväsarja: kaikki kolme, delta |
| fy5-3 | 26 | 3 | inquiry.json (8), lesson.md (5), exercises/exercises.json (9), exercises/solutions.md (7) | oppitunti + tehtäväsarja: kaikki kolme, delta |
| fy5-4 | 27 | 1 | inquiry.json (9), lesson.md (3), exercises/exercises.json (10), exercises/solutions.md (6) | oppitunti + tehtäväsarja: kaikki kolme, delta |
| fy5-5 | 33 | 2 | inquiry.json (6), lesson.md (2), exercises/exercises.json (10), exercises/solutions.md (14), kalvot.json (3) | oppitunti + tehtäväsarja: kaikki kolme, delta |
| fy5-6 | 38 | 1 | inquiry.json (9), lesson.md (5), exercises/exercises.json (7), exercises/solutions.md (17), kalvot.json (1) | oppitunti + tehtäväsarja: kaikki kolme, delta |
| fy5-7 | 25 | 3 | inquiry.json (13), lesson.md (2), exercises/exercises.json (5), exercises/solutions.md (8) | oppitunti + tehtäväsarja: kaikki kolme, delta |
| fy5-8 | 31 | 1 | inquiry.json (9), lesson.md (6), exercises/exercises.json (9), exercises/solutions.md (6), kalvot.json (2) | oppitunti + tehtäväsarja: kaikki kolme, delta |
| fy5-9 | 41 | 3 | inquiry.json (16), lesson.md (6), exercises/exercises.json (10), exercises/solutions.md (11), kalvot.json (1) | oppitunti + tehtäväsarja: kaikki kolme, delta |
| fy5-10 | 45 | 2 | inquiry.json (16), lesson.md (3), exercises/exercises.json (17), exercises/solutions.md (7), exit-ticket.json (1), kalvot.json (3) | oppitunti + tehtäväsarja: kaikki kolme, delta |
| fy5-11 | 38 | 4 | inquiry.json (5), lesson.md (4), exercises/exercises.json (19), exercises/solutions.md (14) | oppitunti + tehtäväsarja: kaikki kolme, delta |
| fy5-12 | 34 | 3 | inquiry.json (8), lesson.md (4), exercises/exercises.json (16), exercises/solutions.md (8), kalvot.json (1) | oppitunti + tehtäväsarja: kaikki kolme, delta |
| fy5-13 | 28 | 0 | inquiry.json (9), lesson.md (1), exercises/exercises.json (8), exercises/solutions.md (9), kalvot.json (1) | oppitunti + tehtäväsarja: kaikki kolme, delta |
| fy5-14 | 41 | 0 | inquiry.json (11), lesson.md (6), exercises/exercises.json (13), exercises/solutions.md (10), kalvot.json (1) | oppitunti + tehtäväsarja: kaikki kolme, delta |
| fy5-15 | 50 | 0 | inquiry.json (13), lesson.md (7), exercises/exercises.json (14), exercises/solutions.md (15), kalvot.json (1) | oppitunti + tehtäväsarja: kaikki kolme, delta |
| fy5-16 | 40 | 5 | inquiry.json (8), lesson.md (9), exercises/exercises.json (15), exercises/solutions.md (11), exit-ticket.json (1), kalvot.json (1) | oppitunti + tehtäväsarja: kaikki kolme, delta |
| fy5-17 | 37 | 0 | inquiry.json (10), lesson.md (7), exercises/exercises.json (10), exercises/solutions.md (8), exit-ticket.json (1), kalvot.json (1) | oppitunti + tehtäväsarja: kaikki kolme, delta |
| koe | 28 | 1 | tasks.json (13), solutions.md (16) | koe: kaikki kolme, delta |
| sovella | 17 | 1 | tasks.json (10), solutions.md (8) | sovella: kaikki kolme, delta |
| rutiinit | 17 | 1 | fy5-r-aaltokuvaaja.json (2), fy5-r-gravitaatio.json (2), fy5-r-intensiteetti.json (1), fy5-r-interferenssi.json (3), fy5-r-jarjistys.json (1), fy5-r-kaiku.json (2), fy5-r-melualtistus.json (1), fy5-r-ratanopeus.json (2), fy5-r-satelliitti.json (1), fy5-r-seisova-aalto.json (1), fy5-r-tukivoimat.json (1), fy5-r-varahtelykuvaaja.json (1) | 12 pohjaa: kaikki kolme, delta |
| **Yhteensä** | **650** | **32** | | |

Katselmoinnit on arvioitu luokittelun `wording`/`numbers` mukaan (`scripts/reviews.py`): kumpikin vaatii tieteen, pedagogiikan ja ulkoasun delta-katselmoinnin. `reviews.py scope` ratkaisee lopullisesti korjausten jälkeen. Jos merkitys muuttuu suomessa (luokka B), myös en- ja selkosuomiversio on tarkistettava.

## Luokka B koottuna

| Id | Peruste |
| --- | --- |
| fy5-1/18 | opettajan hyväksymä vihje, B 593 |
| fy5-3/6 | muuttaa sisältöä tai vaatii uutta tekstiä: väärä vai; mitattava suure on kulma |
| fy5-3/11 | muuttaa sisältöä tai vaatii uutta tekstiä: kiihtyvyys ei ole nopeuden muutos |
| fy5-3/20 | opettajan hyväksymä vihje, B 593 |
| fy5-4/13 | opettajan hyväksymä vihje, B 593 |
| fy5-5/3 | muuttaa sisältöä tai vaatii uutta tekstiä: "lyhimpänä nuolena" ei kerro merkitystä |
| fy5-5/9 | opettajan hyväksymä vihje, B 593 |
| fy5-6/11 | muuttaa sisältöä tai vaatii uutta tekstiä: keinotekoinen määritelmä |
| fy5-7/16 | opettajan hyväksymä vihje, B 593 |
| fy5-7/19 | opettajan hyväksymä vihje, B 593 |
| fy5-7/20 | opettajan hyväksymä tehtävä, B 1169 |
| fy5-8/16 | opettajan hyväksymä vihje, B 593 |
| fy5-9/8 | opettajan hyväksymä teksti, B 1038/1047 |
| fy5-9/9 | opettajan hyväksymä teksti, B 1038/1047 |
| fy5-9/10 | opettajan hyväksymä teksti, B 1038/1047 |
| fy5-10/20 | opettajan hyväksymä vihje, B 593 |
| fy5-10/25 | opettajan hyväksymä vihje, B 593 |
| fy5-11/13 | opettajan hyväksymä vihje, B 593 |
| fy5-11/18 | opettajan hyväksymä vihje, B 593 |
| fy5-11/23 | opettajan hyväksymä vihje, B 593 |
| fy5-11/28 | muuttaa sisältöä tai vaatii uutta tekstiä: valo kulkee kyllä ohi |
| fy5-12/1 | opettajan hyväksymä simulaatioteksti, B 606 |
| fy5-12/17 | opettajan hyväksymä vihje, B 593 |
| fy5-12/18 | opettajan hyväksymä vihje, B 593 |
| fy5-16/17 | muuttaa sisältöä tai vaatii uutta tekstiä: virkakielinen lauseenvastike |
| fy5-16/22 | opettajan hyväksymä vihje, B 593 |
| fy5-16/23 | opettajan hyväksymä vihje, B 593 |
| fy5-16/28 | muuttaa sisältöä tai vaatii uutta tekstiä: epäselvä viittaus: siitä |
| fy5-16/41 | muuttaa sisältöä tai vaatii uutta tekstiä: vaimennus 8 dB: yksi numero |
| koe/8 | muuttaa sisältöä tai vaatii uutta tekstiä: kysymys epämääräinen |
| sovella/3 | muuttaa sisältöä tai vaatii uutta tekstiä: epäselvä: merkitystä mihin |
| rutiinit/12 | muuttaa sisältöä tai vaatii uutta tekstiä: vertailuaikaa ei selitetä |

## Löydökset luvuittain

### fy5-1

| Id | Paikka | Nyt | Ehdotus | Syy | Luokka |
| --- | --- | --- | --- | --- | --- |
| 1 | inquiry.json: hook.text | avaimen, jonka varsi on kaksi kertaa pidempi, ja | avaimen, jonka varsi on kaksi kertaa niin pitkä, ja | "n kertaa" + komparatiivi on monitulkintainen | A |
| 2 | inquiry.json: pred-1.prompt | jos tartut varteen kaksi kertaa kauempaa, $0{,}30\,\text{m}$:n päästä? | jos tartut varteen kaksi kertaa niin kaukaa, $0{,}30\,\text{m}$:n päästä? | "n kertaa" + komparatiivi on monitulkintainen | A |
| 3 | inquiry.json: pred-1.choices[3].feedback | Vääntövaikutus kasvaa suoraan verrannollisesti etäisyyteen: kaksinkertainen etäisyys, puolet voimasta. | Vääntövaikutus on suoraan verrannollinen etäisyyteen: kun etäisyys kaksinkertaistuu, riittää puolet voimasta. | väärä rakenne, vajaa lause | A |
| 4 | inquiry.json: simulaatio.model | Kaikki kulmat $0^\circ$:n ja $180^\circ$:n välillä kiertävät mutteria aukeamissuuntaan eli vastapäivään; päätearvoilla momentti on nolla. | Kaikilla kulmilla $0^\circ$:n ja $180^\circ$:n välillä voima kiertää mutteria aukeamissuuntaan eli vastapäivään; päätearvoilla momentti on nolla. | kulma tekijänä | A |
| 5 | inquiry.json: exp-1.question.prompt | Laske taulukon rivin $d = 0{,}20\,\text{m}$ pienimmästä avaavasta voimasta momentti, jonka mutteri vaatii. | Katso taulukosta pienin voima, joka avasi mutterin, kun $d = 0{,}20\,\text{m}$. Laske sen avulla momentti, jonka mutteri vaatii. | raskas substantiiviketju, tehtävä epäselvä | A! |
| 6 | inquiry.json: johtopaatos.criteria[0] | Vastaus kertoo, että mutteri aukeaa, kun | Kerroin, että mutteri aukeaa, kun | vastaus tekijänä; muissa luvuissa "Kerroin" | A |
| 7 | inquiry.json: johtopaatos.criteria[1] | Vastaus käyttää kokeen 1 tuloksia: | Käytin kokeen 1 tuloksia: | vastaus tekijänä; muissa luvuissa "Kerroin" | A |
| 8 | inquiry.json: johtopaatos.criteria[2] | Vastaus kertoo, että vinon voiman varsi | Kerroin, että vinon voiman varsi | vastaus tekijänä; muissa luvuissa "Kerroin" | A |
| 9 | inquiry.json: johtopaatos.criteria[3] | Vastaus käyttää kokeen 2 tulosta, | Käytin kokeen 2 tulosta, | vastaus tekijänä; muissa luvuissa "Kerroin" | A |
| 10 | inquiry.json: johtopaatos.model | Kuvaajassa saman mutterin yritykset jakautuvat samalla rajalla, koska aukeaminen riippuu vain tulosta $Fr$. | Kuvaajassa sama rajakäyrä erottaa onnistuneet ja epäonnistuneet yritykset, koska aukeaminen riippuu vain tulosta $Fr$. | epäselvä: mitä raja jakaa | A |
| 11 | inquiry.json: virhe.choices[0].feedback | Vino voima kiertää vain varrellaan, joka on akselin kohtisuora etäisyys vaikutussuorasta. | Vinon voiman momentti lasketaan voiman varren avulla, ja varsi on akselin kohtisuora etäisyys vaikutussuorasta. | epäluonnollinen: kiertää varrellaan | A |
| 12 | inquiry.json: siirto.mistakes[1].feedback | Kun puomi on $40^\circ$ vaakatasosta, painon vaakasuora etäisyys akselista on $1{,}50\,\text{m}\cdot\cos 40^\circ$, ei $\sin 40^\circ$. | Kun puomi on $40^\circ$:n kulmassa vaakatasoon nähden, painon vaikutuskohdan vaakasuora etäisyys akselista on $1{,}50\,\text{m}\cdot\cos 40^\circ$, ei $1{,}50\,\text{m}\cdot\sin 40^\circ$. | kulman ilmaus vajaa, vertailu ontuu | A |
| 13 | inquiry.json: check-3.criteria[0] | Vastaus kertoo, että ovi kiertyy | Kerron, että ovi kiertyy | vastaus tekijänä; muissa luvuissa "Kerroin" | A |
| 14 | inquiry.json: check-3.criteria[1] | Vastaus kertoo, että kahva kaukana saranoista antaa pitkän voiman varren, joten pienikin voima antaa riittävän momentin. | Kerron, että kaukana saranoista olevasta kahvasta työnnettäessä voiman varsi on pitkä, joten pienikin voima riittää avaamaan oven. | vastaus ja kahva tekijöinä | A |
| 15 | inquiry.json: check-3.criteria[2] | Vastaus kertoo, että oven tasossa | Kerron, että oven tasossa | vastaus tekijänä; muissa luvuissa "Kerroin" | A |
| 16 | exercises/exercises.json: fy5-1-L1-07.text | Oven kahvaan vedetään narulla | Oven kahvasta vedetään narulla | väärä sija | A |
| 17 | exercises/exercises.json: fy5-1-L1-07.choices[0].text | vaikka voiman suunta on oven suuntainen | vaikka voima on oven suuntainen | suunta ei ole suuntainen | A |
| 18 | exercises/exercises.json: fy5-1-L3-01.mistakes[0].feedback | Mikä on voiman varsi, eli akselin kohtisuora etäisyys voiman vaikutussuorasta? | Mikä on voiman varsi eli akselin kohtisuora etäisyys voiman vaikutussuorasta? | turha pilkku ennen eli-sanaa | B |
| 19 | exercises/solutions.md: fy5-1-L1-01; myös solutions.md fy5-1-L2-02 Järkevyys: 'Noin kolmasosametrin varrella momentti on noin kolmasosa voiman lukuarvosta' | Neljäsosametrin varrella momentti on neljäsosa voiman lukuarvosta: | Kun varsi on neljäsosametri, momentin lukuarvo on neljäsosa voiman lukuarvosta: | momentti ei ole osa lukuarvosta | A |
| 20 | exercises/solutions.md: fy5-1-L1-08 | on sovinnon mukaan negatiivinen | on sopimuksen mukaan negatiivinen | väärä sana, teoriassa sopimus | A |
| 21 | exercises/solutions.md: fy5-1-L2-01 | Naru on vinossa ovea vastaan, | Naru on vinossa oveen nähden, | väärä rektio | A |
| 22 | exercises/solutions.md: fy5-1-L2-04 | Voima on vinossa vipua vastaan, | Voima on vinossa vipuun nähden, | väärä rektio | A |
| 23 | exercises/solutions.md: fy5-1-L2-07 | joten mittaukseen sisältyy matka $0{,}030\,\text{m}$ reunasta akselille, joka on akselin toisella puolella eikä kuulu varteen. | joten mittaukseen sisältyy myös matka reunasta akselille, $0{,}030\,\text{m}$. Tämä matka on akselin toisella puolella eikä kuulu varteen. | joka viittaa väärään sanaan | A |
| 24 | exercises/solutions.md: fy5-1-L3-04 | Hinta on pienempi nopeus: suuri takahammaspyörä saa pyörän pyörimään hitaammin samalla poljinnopeudella. | Haittana on pienempi nopeus: kun takahammaspyörä on suuri, takapyörä pyörii hitaammin samalla polkemisnopeudella. | käännöslaina, pyörä monitulkintainen | A |
| 25 | exercises/solutions.md: fy5-1-L3-04 | Kammen varsi on suurempi kuin etuhammaspyörän säde, | Kampi on pidempi kuin etuhammaspyörän säde, | varsi on pitkä, ei suuri | A |
| 26 | exercises/solutions.md: fy5-1-L3-04 | $9\,\text{cm}$:n säde on suuri takahammaspyörä, ja sen antama momentti | takahammaspyörä, jonka säde on $9\,\text{cm}$, on suuri, ja ketjun voiman momentti siinä | säde ei ole hammaspyörä | A |
| 27 | exercises/solutions.md: fy5-1-L3-05 | Avaimen kannattavuuden ratkaisee varsi $r$, ei pelkkä pituus $d$. | Paras avain on se, jolla voiman varsi $r$ on pisin. Pelkkä etäisyys $d$ ei ratkaise. | kannattavuus on väärä sana | A |
| 28 | kalvot.json: juuttunut.right[1].p | Kaverin avaimen varsi on kaksi kertaa pidempi, ja | Kaverin avaimen varsi on kaksi kertaa niin pitkä, ja | "n kertaa" + komparatiivi on monitulkintainen | A |

### fy5-2

| Id | Paikka | Nyt | Ehdotus | Syy | Luokka |
| --- | --- | --- | --- | --- | --- |
| 1 | inquiry.json: simulaatio.howto | Saman laatikon massan kaikilla asetuksilla nuolet ovat samassa mittakaavassa; raskaampi laatikko pienentää mittakaavaa, | Kun laatikon massa pysyy samana, nuolten mittakaava ei muutu; raskaampi laatikko pienentää mittakaavaa, | raskas, vaikea jäsentää | A |
| 2 | inquiry.json: virhe.choices[0].text | Tukivoimat ovat yhtä pitkät, vaikka $\overline{N}_2$:n pitäisi olla pidempi kuin $\overline{N}_1$. | Tukivoimien nuolet ovat yhtä pitkät, vaikka nuolen $\overline{N}_2$ pitäisi olla pidempi kuin nuolen $\overline{N}_1$. | nuoli on pitkä, ei voima | A |
| 3 | inquiry.json: tarkistus-1.choices[1].text | Kun hyllyn yläreunan etureuna on siirtynyt | Kun hyllyn yläosan etureuna on siirtynyt | reunan reuna | A |
| 4 | lesson.md: Milloin kappale kaatuu | Tarkastelu olettaa, ettei kappaletta kaada mikään muu voima, kuten työntö tai tuuli. | Tässä oletetaan, ettei mikään muu voima, kuten työntö tai tuuli, kaada kappaletta. | tarkastelu tekijänä | A |
| 5 | lesson.md: Momenttipisteen valinta | Tapa antaa saman tuloksen kuin koko voiman varsi: koko voiman varsi on | Tulos on sama, jos momentti lasketaan koko voiman ja sen varren avulla: koko voiman varsi on | vertailu ontuu, toisto | A |
| 6 | lesson.md: Kaksi tukea | Tuet ovat $0{,}40\,\text{m}$ ja $1{,}20\,\text{m}$:n päässä painopisteestä. | Tuet ovat $0{,}40\,\text{m}$:n ja $1{,}20\,\text{m}$:n päässä painopisteestä. | sijapääte puuttuu | A |
| 7 | lesson.md: Kaksi tukea | lähempi tuki kantaa kolminkertaisen voiman, eli $\tfrac{3}{4}$ painosta, ja kauempi tuki kantaa $\tfrac{1}{4}$. | lähempi tuki kantaa kolme kertaa niin paljon kuin kauempi. Lähempi tuki kantaa siis $\tfrac{3}{4}$ painosta ja kauempi $\tfrac{1}{4}$. | kolminkertainen mihin nähden | A |
| 8 | lesson.md: Yleinen virhekäsitys | kaksi tukea kantavat aina puolet painosta | kaksi tukea kantaa aina kumpikin puolet painosta | kongruenssi; yhdessä vai kumpikin | A |
| 9 | exercises/exercises.json: fy5-2-L1-05.text | Kuinka kaukana kevyemmästä punnuksesta tangon yhteinen painopiste on eli mistä kohdasta | Kuinka kaukana kevyemmästä punnuksesta punnusten yhteinen painopiste on eli mistä kohdasta | minkä yhteinen painopiste | A |
| 10 | exercises/exercises.json: fy5-2-L1-06.choices[0].feedback | Kiertymisen estää vasta momenttiehto, ja se on tässä tilanteessa rikki: voimat eivät ole samalla suoralla. | Kappale pysyy kiertymättä vain, jos myös momenttiehto täyttyy. Tässä se ei täyty, koska voimat eivät ole samalla suoralla. | ehto ei ole "rikki" | A |
| 11 | exercises/exercises.json: fy5-2-L1-07.text | Kuinka kaukana tukipisteestä toisella puolella $40\,\text{kg}$:n lapsen on istuttava, | Kuinka kaukana tukipisteestä $40\,\text{kg}$:n lapsen on istuttava laudan toisella puolella, | epäluonteva sanajärjestys | A |
| 12 | exercises/exercises.json: fy5-2-L2-07.text | ja mitta tuettiin terävälle tuelle siitä kohdasta $x$, jossa se pysyi vaakasuorassa. | ja mitta asetettiin terävän tuen päälle. Tuelle etsittiin kohta $x$, jossa mitta pysyi vaakasuorassa. | tukea tuelle, epäselvä koe | A |
| 13 | exercises/exercises.json: fy5-2-L2-08.choices[0].feedback | Jos rivin luulee virheelliseksi, ajattelee, että momentit pitää laskea painopisteen suhteen. | Jos pidit riviä virheellisenä, ajattelit ehkä, että momentit pitää laskea painopisteen suhteen. | puuttuva subjekti, puhuttelu | A |
| 14 | exercises/exercises.json: fy5-2-L2-08.choices[2].feedback | Jos rivin luulee virheelliseksi, ajattelee ehkä, että kumpikin tuki kantaa puolet painoista eli | Jos pidit riviä virheellisenä, ajattelit ehkä, että kumpikin tuki kantaa puolet painoista eli | puuttuva subjekti, puhuttelu | A |
| 15 | exercises/exercises.json: fy5-2-L2-08.choices[3].feedback | Jos rivin luulee virheelliseksi, ajattelee ehkä, että purkin paino | Jos pidit riviä virheellisenä, ajattelit ehkä, että purkin paino | puuttuva subjekti, puhuttelu | A |
| 16 | exercises/exercises.json: fy5-2-L3-01.text | Kuinka kauas lankun vasemmasta päästä maalari voi kävellä oikeanpuoleisen pukin yli ennen kuin lankku alkaa kaatua? | Maalari kävelee lankkua pitkin oikealle. Kuinka kaukana lankun vasemmasta päästä hän on, kun lankku alkaa kaatua oikeanpuoleisen pukin yli? | kaksi vertailukohtaa, epäselvä etäisyys | A! |
| 17 | exercises/exercises.json: fy5-2-L3-04.text | Hänen painonsa vaikuttaa tikkaiden suoralla sillä kohdalla, jossa hän on. | Hänen painonsa vaikuttaa siinä tikkaiden kohdassa, jossa hän on. | epäluonnollinen ilmaus | A |
| 18 | exercises/exercises.json: fy5-2-L3-05.text | ja keksi yksi muutos, joka sallisi pidemmän kurkottelun. | ja keksi yksi muutos, jonka ansiosta tuolilla voisi kurkottaa pidemmälle. | käännöksen makuinen | A |
| 19 | exercises/solutions.md: fy5-2-L1-01 | Voimakuviossa raudalla on käden voima $F_\text{k}$ alas, | Voimakuviossa rautaan vaikuttavat käden voima $F_\text{k}$ alas, | voima vaikuttaa kappaleeseen | A |
| 20 | exercises/solutions.md: fy5-2-L2-07 | Punnus kiertää mittaa tukikohdan toiselle puolelle ja mitan paino toiselle. | Punnuksen paino kiertää mittaa tukikohdan ympäri yhteen suuntaan ja mitan paino toiseen. | kiertää puolelle: väärä ilmaus | A |
| 21 | exercises/solutions.md: fy5-2-L2-07 | eikä selvää suuntaa punnuksen mukana ole, | eikä tulos muutu selvästi mihinkään suuntaan, kun punnuksen massa kasvaa, | käsittämätön lyhenne | A |
| 22 | exercises/solutions.md: fy5-2-L2-07 | Takaisin tarkistus: | Tarkistus: | ei ole suomea | A |
| 23 | exercises/solutions.md: fy5-2-L3-01 | koska hän on kolme kertaa lankkua raskaampi | koska hänen massansa on kolme kertaa niin suuri kuin lankun | "n kertaa" + komparatiivi on monitulkintainen | A |
| 24 | exercises/solutions.md: fy5-2-L3-05 | Kurkottelun sallisi pidemmälle esimerkiksi etujalkojen siirtäminen kauemmas eteenpäin, | Pidemmälle voisi kurkottaa esimerkiksi, jos etujalat olisivat kauempana edessä, | väärä rakenne | A |
| 25 | exercises/solutions.md: fy5-2-L3-05 | ja jaettuna kokonaismassalla $80{,}0$ yhteinen painopiste on | ja kun se jaetaan kokonaismassalla $80{,}0$, yhteiseksi painopisteeksi saadaan | jaettuna viittaa väärin | A |
| 26 | exit-ticket.json: [1].a | jonka päihin vaikuttaa yhtä suuret ja vastakkaiset voimat | jonka päihin vaikuttavat yhtä suuret ja vastakkaiset voimat | kongruenssi | A |
| 27 | kalvot.json: ratk.notes | B kantaa kaksinkertaisesti. | B kantaa kaksi kertaa niin paljon kuin A. | kaksinkertaisesti mihin nähden | A |

### fy5-3

| Id | Paikka | Nyt | Ehdotus | Syy | Luokka |
| --- | --- | --- | --- | --- | --- |
| 1 | inquiry.json: hook.question | Jos karusellin kaikki kohdat tekevät kierroksen yhtä nopeasti, miksi reunalla liikutaan lujempaa, | Jos karusellin kaikki kohdat tekevät kierroksen samassa ajassa, miksi reunalla liikutaan lujempaa, | "yhtä nopeasti" on ristiriidassa lujempaa-sanan kanssa | A |
| 2 | inquiry.json: ennuste-2.prompt | Miten Ainon ratanopeus suhtautuu Eetun ratanopeuteen? | Kuinka suuri Ainon ratanopeus on Eetun ratanopeuteen verrattuna? | suhtautua: käännöksen makuinen | A |
| 3 | inquiry.json: simulaatio.text | Oikea tai alempi paneeli näyttää, miten nopeus muuttuu. | Paneeli *Nopeuden muutos* näyttää, miten nopeus muuttuu. | epäselvä viittaus paikkaan | A |
| 4 | inquiry.json: simulaatio.howto | jättää kuvaan kiekon paikat ja nopeudet kahdentoista yhtä pitkän aikavälin päästä viimeisen kierroksen ajalta. | jättää kuvaan kiekon paikat ja nopeudet viimeisen kierroksen ajalta. Ne on merkitty kaksitoista kertaa kierroksessa yhtä pitkin aikavälein. | käsittämätön aikailmaus | A! |
| 5 | inquiry.json: simulaatio.howto | piirtää nopeuden $\overline{v}_1$ kahdestoistaosakierroksen takaa ja nykyisen nopeuden $\overline{v}_2$ samasta pisteestä; | piirtää samasta pisteestä kaksi nopeutta: $\overline{v}_1$ on kiekon nopeus kahdestoistaosakierrosta aikaisemmin ja $\overline{v}_2$ nykyinen nopeus; | raskas, epäselvä ajankohta | A |
| 6 | inquiry.json: koe-1.intro | jotta näet, riippuuko lähtösuunta katkaisukohdasta vai säteestä; | jotta näet, riippuuko kulma $\alpha$ katkaisukohdasta tai säteestä; | väärä vai; mitattava suure on kulma | B! |
| 7 | inquiry.json: siirto.solution | noin sata kertaa nopeammin kuin matkustajalentokone | noin sata kertaa niin nopeasti kuin matkustajalentokone | "n kertaa" + komparatiivi on monitulkintainen | A |
| 8 | inquiry.json: tarkistus-2.mistakes[1].feedback | Muunna ensin sekunteihin: | Muunna se ensin kierroksiksi sekunnissa: | taajuutta ei muunneta sekunteihin | A |
| 9 | lesson.md: Ympyrärata: jaksonaika ja ratanopeus | vaikka molemmat tekevät kierroksen yhtä nopeasti? | vaikka molemmat tekevät kierroksen samassa ajassa? | yhtä nopeasti / lujempaa -ristiriita | A |
| 10 | lesson.md: Suunnan muutos on nopeuden muutos | kun aikaväli on lyhyempi kuin yksi kierros. | kun aikaväli on lyhyempi kuin kierrosaika. | aikaa verrataan kierrokseen | A |
| 11 | lesson.md: Suunnan muutos on nopeuden muutos; myös inquiry.json tarkistus-1.choices[2].feedback: 'Kiihtyvyys tarkoittaa nopeuden muutosta, ja nopeus muuttuu myös silloin' | Kiihtyvyys tarkoittaa nopeuden muutosta, ei pelkästään vauhdin muutosta. | Kiihtyvyys kertoo, kuinka nopeasti nopeus muuttuu, eikä nopeuden muutos tarkoita pelkästään vauhdin muutosta. | kiihtyvyys ei ole nopeuden muutos | B |
| 12 | lesson.md: Kaava: Ratanopeus | Kaikki karusellin kohdat tekevät kierroksen yhtä nopeasti, mutta reunalla kuljettu matka on pidempi kuin akselin lähellä. | Kaikki karusellin kohdat tekevät kierroksen samassa ajassa, mutta reunalla kuljettu matka on pidempi kuin akselin lähellä. | yhtä nopeasti johtaa harhaan | A |
| 13 | lesson.md: Kaava: Ratanopeus | kaksi kertaa kauempana keskipisteestä seisova lapsi kulkee samassa ajassa kaksi kertaa pidemmän matkan | kaksi kertaa niin kaukana keskipisteestä seisova lapsi kulkee samassa ajassa kaksinkertaisen matkan | "n kertaa" + komparatiivi on monitulkintainen | A |
| 14 | exercises/exercises.json: fy5-3-L1-04.text | Jää on kitkaton, ja kiekko ei osu mihinkään. | Jää on kitkaton, eikä kiekko osu mihinkään. | ja ei → eikä | A |
| 15 | exercises/exercises.json: fy5-3-L1-12.text | Arvioi ensin päässä, minkä suuruusluokan nopeudella päiväntasaajalla seisova ihminen kulkee Maan pyörimisen vuoksi. | Arvioi päässälaskuna, mitä suuruusluokkaa on nopeus, jolla päiväntasaajalla seisova ihminen liikkuu Maan pyörimisen vuoksi. | kömpelö kysymys, ensin-sanalla ei jatkoa | A |
| 16 | exercises/exercises.json: fy5-3-L2-04.text | Kuinka suuri on ratanopeus samassa lavassa kohdassa, joka on $20\,\text{m}$:n päässä akselista? | Kuinka suuri ratanopeus on saman lavan kohdassa, joka on $20\,\text{m}$:n päässä akselista? | kaksi paikallissijaa peräkkäin | A |
| 17 | exercises/exercises.json: fy5-3-L2-06.text | Taulukossa on kolmen Maata kiertävän satelliitin likimääräiset ratojen säteet $r$ Maan keskipisteestä ja kierrosajat $T$ | Taulukossa on kolmen Maata kiertävän satelliitin ratojen likimääräiset säteet $r$ Maan keskipisteestä mitattuina ja kierrosajat $T$ | sanajärjestys, vajaa määrite | A |
| 18 | exercises/exercises.json: fy5-3-L2-07.text | Renkaan halkaisija on $64\,\text{cm}$ ja se pyörii | Renkaan halkaisija on $64\,\text{cm}$, ja rengas pyörii | pilkku puuttuu, se viittaa halkaisijaan | A |
| 19 | exercises/exercises.json: fy5-3-L2-08.text | Kuvan karuselli pyörii tasaisesti ja tekee $20\,\tfrac{1}{\text{min}}$. | Kuvan karuselli pyörii tasaisesti ja tekee $20$ kierrosta minuutissa. | verbiltä puuttuu kohde | A |
| 20 | exercises/exercises.json: fy5-3-L3-03.mistakes[0].feedback | Kumpi ratas pyörii useammin? | Kumpi ratas tekee enemmän kierroksia sekunnissa? | pyörii useammin on epäselvä | B |
| 21 | exercises/exercises.json: fy5-3-L3-04.text | a) Laske laukaisupaikkojen ratanopeudet Maan pyörimisen mukana. | a) Laske, kuinka suurella ratanopeudella kukin laukaisupaikka liikkuu Maan pyörimisen mukana. | raskas substantiivirakenne | A |
| 22 | exercises/exercises.json: fy5-3-L3-05.text | Viereisten uran kierrosten väli on | Uran vierekkäisten kierrosten väli on | väärä sanajärjestys | A |
| 23 | exercises/solutions.md: fy5-3-L2-02 | ja gondoli kulkee sen noin kolmanneksen metrin sekuntivauhdilla, | ja gondoli kulkee noin kolmasosametrin sekunnissa, | epäluonnollinen vauhdin ilmaus | A |
| 24 | exercises/solutions.md: fy5-3-L1-06 | vaan se kääntyy kierroksen aikana kokonaisen kierroksen, vaikka vauhti on vakio. | vaan se kääntyy yhden kierroksen aikana $360^\circ$, vaikka vauhti on vakio. | kierroksen aikana kierroksen | A |
| 25 | exercises/solutions.md: fy5-3-L1-07 | kierroksia mahtuu sekunnissa | kierroksia mahtuu sekuntiin | väärä sija | A |
| 26 | exercises/solutions.md: fy5-3-L2-05 | koska kellon käynnistys ja pysäytys sisältävät reaktioajan virheen. Kun mitataan kymmenen kierrosta kerralla, sama virhe jakautuu kymmenelle kierrokselle ja kierrosajan virhe on kymmenesosa. | koska reaktioaika aiheuttaa virheen, kun kello käynnistetään ja pysäytetään. Kun mitataan kymmenen kierrosta kerralla, sama virhe jakautuu kymmenelle kierrokselle ja kierrosajan virhe on vain kymmenesosa siitä. | käynnistys ei sisällä virhettä; mistä kymmenesosa | A |
| 27 | exercises/solutions.md: fy5-3-L2-06 | matalan radan kierros on noin $15$ kertaa lyhyempi kuin geostationaarisen, kun taas kehä on vain noin $6$ kertaa lyhyempi | geostationaarisen radan kierrosaika on noin $15$-kertainen matalaan rataan verrattuna, kun taas kehä on vain noin $6$-kertainen | "n kertaa" + komparatiivi on monitulkintainen | A |
| 28 | exercises/solutions.md: fy5-3-L3-05 | saadaan jakamalla uran säteen kasvu kierrosten välillä. | saadaan, kun säteen kasvu jaetaan vierekkäisten kierrosten välimatkalla. | kierrosten välillä on monitulkintainen | A |
| 29 | exercises/solutions.md: fy5-3-L2-08 | Piste $B$ on kolme kertaa kauempana keskipisteestä, joten | Piste $B$ on kolme kertaa niin kaukana keskipisteestä, joten | "n kertaa" + komparatiivi on monitulkintainen | A |

### fy5-4

| Id | Paikka | Nyt | Ehdotus | Syy | Luokka |
| --- | --- | --- | --- | --- | --- |
| 1 | inquiry.json: pred-1.choices[1].feedback | Nopeammalla autolla nopeusnuoli on pidempi, joten saman suunnanmuutoksen nopeuden muutos on suurempi. | Nopeammalla autolla nopeusnuoli on pidempi, joten sama suunnanmuutos merkitsee suurempaa nopeuden muutosta. | genetiiviketju, vaikea ymmärtää | A |
| 2 | inquiry.json: pred-2.choices[0].feedback (3 kohtaa); myös inquiry.json pred-2.choices[1].feedback, pred-2.choices[2].feedback ('se kaartaa loivemmin…'), johtopaatos.model | auto kaartaa loivemmin kuin rata, ja sitä suoremmin mitä suurempi nopeus, | auto kaartaa loivemmin kuin rata, sitä loivemmin, mitä suurempi nopeus on, | pilkku ja verbi puuttuvat, suoremmin/loivemmin | A |
| 3 | inquiry.json: simulaatio.model | Auto ja nuolet on piirretty selvyyden vuoksi suuremmiksi kuin mittakaavassa, ja rata on aina samankokoinen kuvassa. | Auto ja nuolet on piirretty selvyyden vuoksi liian suuriksi rataan verrattuna, ja rata näkyy kuvassa aina samankokoisena. | vajaa vertailu | A |
| 4 | inquiry.json: johtopaatos.criteria[0] | Vastaus kertoo, että kaksinkertainen nopeus vaatii nelinkertaisen kitkan, ja käyttää taulukon lukuja. | Kerroin, että kaksinkertainen nopeus vaatii nelinkertaisen kitkan, ja perustelin sen taulukon luvuilla. | vastaus tekijänä; muissa luvuissa "Kerroin" | A |
| 5 | inquiry.json: johtopaatos.criteria[1] | Vastaus kertoo, että auto pysyy | Kerroin, että auto pysyy | vastaus tekijänä; muissa luvuissa "Kerroin" | A |
| 6 | inquiry.json: johtopaatos.criteria[2] | Vastaus kertoo, että kitka osoittaa | Kerroin, että kitka osoittaa | vastaus tekijänä; muissa luvuissa "Kerroin" | A |
| 7 | inquiry.json: johtopaatos.model | Ulospäin työntävää voimaa ei tarvita selittämään liikettä. | Liikkeen selittämiseen ei tarvita ulospäin työntävää voimaa. | käännöksen makuinen infinitiivi | A |
| 8 | inquiry.json: virhe.choices[2].feedback; myös lesson.md Tiivistelmä ('ei oma voimansa'); exercises/solutions.md fy5-4-L2-07 ('eikä oma voimansa'); kalvot.json slides[10] ('ei ole oma voimansa') | Keskeisvoima ei ole oma voimansa, vaan voimien summa. | Keskeisvoima ei ole erillinen voima vaan voimien summa. | "oma voimansa" epäluonnollinen, turha pilkku | A |
| 9 | inquiry.json: siirto.prompt | Istuin painaa pohjalla matkustajaa kolme kertaa niin suurella voimalla kuin hänen painonsa. | Pohjalla istuimen tukivoima matkustajaan on kolme kertaa niin suuri kuin hänen painonsa. | vertailu ontuu (voimalla kuin paino) | A |
| 10 | lesson.md: Nopeuden suunta muuttuu, joten kappale kiihtyy | Se osoittaa radan sisäpuolelle, samaan suuntaan kuin aikavälin puolivälistä keskipisteeseen piirretty nuoli, mutta ei täsmälleen keskipisteeseen alku- tai loppuhetken kohdasta. | Se osoittaa radan sisäpuolelle. Suunta on sama kuin nuolella, joka piirretään keskipisteeseen siitä radan kohdasta, jossa kappale on aikavälin puolivälissä. Alku- tai loppuhetken kohdasta katsottuna se ei osoita täsmälleen keskipisteeseen. | ylipitkä, aika ja paikka sekaisin | A |
| 11 | lesson.md: Nopeuden suunta muuttuu, joten kappale kiihtyy | Kun aikaväliä pienennetään, | Kun aikaväliä lyhennetään, | aikaväli on pitkä/lyhyt | A |
| 12 | lesson.md: Kokonaisvoima osoittaa keskipisteeseen | Narun päässä pyörivään kiveen sen tuottaa narun jännitysvoima, ja karusellissa istujaan istuimen ja tuen voimat. | Kun kivi pyörii narun päässä, keskeisvoiman tuottaa narun jännitysvoima. Karusellissa istujan keskeisvoiman tuottavat istuimen ja tuen voimat. | sen-viittaus epäselvä, väärä sija | A |
| 13 | exercises/exercises.json: fy5-4-L1-01.mistakes[0].feedback (8 kohtaa); myös sama palaute: fy5-4-L1-02, L1-03, L1-05, L2-02, L2-04, L2-09, L3-03 | Yksi neliö näyttää jääneen pois. | Nopeuden korotus toiseen potenssiin näyttää jääneen pois. | "yksi neliö" epäselvä | B |
| 14 | exercises/exercises.json: fy5-4-L2-05.text; myös fy5-4-L2-05.data.caption: 'Narun voima' | Narun voima $F$ mitataan voimamittarilla, | Narun jännitysvoima $F$ mitataan voimamittarilla, | termi vaihtelee samassa tehtävässä | A |
| 15 | exercises/exercises.json: fy5-4-L2-06.text | jolla auto juuri ja juuri pysyy radalla, ja määritä niiden keskiarvo. | jolla auto juuri ja juuri pysyy radalla, ja määritä kertoimien keskiarvo. | niiden viittaa yksikköön | A |
| 16 | exercises/exercises.json: fy5-4-L2-06.data.caption | Liukumaton ajo | Suurin nopeus ilman liukumista | taulukon otsikko ei kerro sisältöä | A |
| 17 | exercises/exercises.json: fy5-4-L2-08.text | ja nuoli $\overline{F}$ nopeuden suuntaiseksi nimetty voima. | ja nuoli $\overline{F}$ voima, joka on piirretty nopeuden suuntaan. | suuntaa ei nimetä | A |
| 18 | exercises/exercises.json: fy5-4-L3-01.text | Jäinen tie kaartaa vaakasuorassa, ja kaarteen säde on $60\,\text{m}$. | Jäisen tien kaarre on vaakasuora, ja sen säde on $60\,\text{m}$. | epäluonnollinen adverbiaali | A |
| 19 | exercises/exercises.json: fy5-4-L3-01.text | Millä suurimmalla nopeudella auto voi ajaa kaarteen läpi liukumatta? | Kuinka suurella nopeudella auto voi enintään ajaa kaarteen läpi liukumatta? | millä suurimmalla: käännöslaina | A |
| 20 | exercises/exercises.json: fy5-4-L3-03.text | Turvallisuussyistä tien kitkan ei pidä joutua antamaan autoon suurempaa sivuttaista voimaa kuin $0{,}25$ kertaa auton paino, | Turvallisuussyistä kaarre suunnitellaan niin, että autoon vaikuttava sivuttainen kitkavoima on enintään $0{,}25$ kertaa auton paino, | kitka ei "joudu antamaan", raskas ehto | A! |
| 21 | exercises/exercises.json: fy5-4-L3-04.text | a) Laske silmukan säde kummastakin rivistä ja niiden keskiarvo. | a) Laske silmukan säde kummankin rivin arvoista ja laske sitten säteiden keskiarvo. | niiden viittaa riveihin | A |
| 22 | exercises/exercises.json: fy5-4-L3-05.text | Tie on kallistettu kaarteen sisäreunaa kohti kulmaan $8{,}0\,{}^\circ$ vaakatasosta. | Tie on kallistettu kaarteen sisäreunaa kohti, ja sen kulma vaakatasoon nähden on $8{,}0\,{}^\circ$. | väärä rektio | A |
| 23 | exercises/solutions.md: fy5-4-L3-01 | onnistuisi $\sqrt{8} \approx 2{,}8$ kertaa suuremmalla nopeudella | onnistuisi $\sqrt{8} \approx 2{,}8$-kertaisella nopeudella | "n kertaa" + komparatiivi on monitulkintainen | A |
| 24 | exercises/solutions.md: fy5-4-L1-07 | Liikkeen suuntainen kiihtyvyys muuttaisi vauhtia, mikä ei pidä paikkaansa. | Liikkeen suuntainen kiihtyvyys muuttaisi vauhtia, mutta vauhti pysyy samana. | mikä viittaa väärään väitteeseen | A! |
| 25 | exercises/solutions.md: fy5-4-L3-04 | ja tuntee itsensä ylhäällä kevyeksi, vain noin $0{,}44$-kertaiseksi painoonsa verrattuna ($257{,}4 : 588{,}6$). | ja tuntee itsensä ylhäällä kevyeksi, koska tukivoima on vain noin $0{,}44$-kertainen hänen painoonsa verrattuna ($257{,}4 : 588{,}6$). | matkustaja ei ole 0,44-kertainen | A |
| 26 | exercises/solutions.md: fy5-4-L3-05 | Murtolauseke jaetaan osoittajasta ja nimittäjästä suureella $\cos\alpha$: | Murtolausekkeen osoittaja ja nimittäjä jaetaan luvulla $\cos\alpha$: | väärä sija | A |
| 27 | exercises/solutions.md: fy5-4-L3-05 | Ilman kitkaa kaarre kulkisi nopeudella $v_0 \approx 48\,\text{km/h}$, | Ilman kitkaa auto voisi ajaa kaarteen nopeudella $v_0 \approx 48\,\text{km/h}$, | kaarre ei kulje | A |
| 28 | exercises/solutions.md: fy5-4-L3-06 | kuvaajasta tässä nopeudessa | kuvaajasta tällä nopeudella | väärä sija | A |

### fy5-5

| Id | Paikka | Nyt | Ehdotus | Syy | Luokka |
| --- | --- | --- | --- | --- | --- |
| 1 | inquiry.json: ennuste-1.choices[0].feedback | pienempi lohkare kiihtyy viisi kertaa enemmän, $41{,}7\,\text{nm/s}^2$, kun suurempi kiihtyy $8{,}34\,\text{nm/s}^2$ | pienemmän lohkareen kiihtyvyys on viisinkertainen, $41{,}7\,\text{nm/s}^2$, kun suuremman kiihtyvyys on $8{,}34\,\text{nm/s}^2$ | "n kertaa" + komparatiivi on monitulkintainen | A |
| 2 | inquiry.json: ennuste-2.choices[0].feedback | kaksinkertainen etäisyys tarkoittaa $2^2 = 4$ kertaa pienempää voimaa | kun etäisyys kaksinkertaistuu, voima pienenee neljäsosaan ($2^2 = 4$) | "n kertaa" + komparatiivi on monitulkintainen | A |
| 3 | inquiry.json: simulaatio.howto | Hyvin pieni voima tai kiihtyvyys piirretään lyhimpänä nuolena. | Hyvin pienelläkin voimalla tai kiihtyvyydellä on näkyvä nuoli, mutta sen pituus ei silloin ole mittakaavassa. | "lyhimpänä nuolena" ei kerro merkitystä | B |
| 4 | inquiry.json: pohdi.prompt | Vertaa ennusteitasi kokeiden mallin arvoihin ja gravitaatiolakiin. | Vertaa ennusteitasi arvoihin, jotka malli antoi kokeissa, ja gravitaatiolakiin. | outo genetiiviketju | A |
| 5 | inquiry.json: siirto.prompt | Kuinka korkealla Maan pinnan yläpuolella Maan luotaimeen kohdistama gravitaatiovoima on puolet sen arvosta Maan pinnalla? | Kuinka korkealla Maan pinnan yläpuolella luotain on, kun Maa vetää sitä voimalla, joka on puolet voimasta Maan pinnalla? | raskas määriteketju, epäselvä sen | A |
| 6 | inquiry.json: tarkistus-2.solution | Yhdessä vaikutukset melkein kumoavat toisensa, joten voima on vähän pienempi kuin alussa, kuten $9{,}0\,\text{N}$ on. | Yhdessä vaikutukset melkein kumoavat toisensa, joten on järkevää, että voima $9{,}0\,\text{N}$ on vain vähän pienempi kuin alussa. | kömpelö virkkeen loppu | A |
| 7 | lesson.md: Ydinajatus | Maan veto saman ihmisen kohdalla on lähes $700\,\text{N}$. | Maa taas vetää $70\,\text{kg}$:n ihmistä lähes $700\,\text{N}$:n voimalla. | "saman ihmisen" epäselvä, outo rakenne | A |
| 8 | lesson.md: Ydinajatus | ja samalla voimalla pienempimassainen Kuu kiihtyy enemmän kuin Maa. | ja sama voima kiihdyttää Kuuta enemmän kuin Maata, koska Kuun massa on pienempi. | kömpelö yhdyssana | A |
| 9 | exercises/exercises.json: fy5-5-L1-01.mistakes[0].feedback (8 kohtaa); myös sama palaute: fy5-5-L1-02, L1-05, L2-01, L2-04, L2-09, L3-03; L1-03:ssa 'Säteen korotus …' | Yksi neliö näyttää jääneen pois. | Etäisyyden korotus toiseen potenssiin näyttää jääneen pois. | "yksi neliö" epäselvä | B |
| 10 | exercises/exercises.json: fy5-5-L1-08.answer (2 kohtaa); myös exercises/solutions.md fy5-5-L1-08: 'Maan keskipisteestä, ei pinnalta' | Hän mittaa etäisyyden pinnalta, | Hän mittaa etäisyyden pinnasta, | väärä sija; muualla "pinnasta" | A |
| 11 | exercises/exercises.json: fy5-5-L2-05.text | Tulkitse säde planeetan pinnaksi ja oleta planeetat pallosymmetrisiksi. | Taulukon säde on etäisyys planeetan keskipisteestä sen pinnalle. Oleta planeetat pallosymmetrisiksi. | säde ei ole pinta | A |
| 12 | exercises/exercises.json: fy5-5-L2-05.text; myös exercises.json fy5-5-L2-05 c-kohta ja solutions.md fy5-5-L2-05: 'pintakenttä' | b) Kuinka moninkertainen Neptunuksen pintakenttä on Uranuksen pintakenttään verrattuna? | b) Kuinka moninkertainen gravitaatiokentän voimakkuus Neptunuksen pinnalla on Uranuksen pinnalla olevaan verrattuna? | selittämätön termi pintakenttä | A |
| 13 | exercises/exercises.json: fy5-5-L2-06.text; myös exercises/solutions.md fy5-5-L2-06 Kysytty ja kohta b; L2-07 Vastaus: 'g suhteessa' | kerro, minkä muotoinen kuvaajan $F$ suhteessa $\tfrac{1}{r^2}$ pitäisi olla. | kerro, minkä muotoinen kuvaajan pitäisi olla, kun $F$ esitetään suureen $\tfrac{1}{r^2}$ funktiona. | rakenteeton lause, tehtävä epäselvä | A! |
| 14 | exercises/exercises.json: fy5-5-L2-08.answer (2 kohtaa); myös choices[1].text: 'neljä kertaa B:n' | Asteroidin B kiihtyvyys on neljä kertaa A:n, $a_{\text{B}} = 4\,a_{\text{A}}$. | Asteroidin B kiihtyvyys on neljä kertaa asteroidin A kiihtyvyys, $a_{\text{B}} = 4\,a_{\text{A}}$. | vajaa vertailu | A |
| 15 | exercises/exercises.json: fy5-5-L2-10.text | Arvioi ensin päässä, minkä suuruusluokan putoamiskiihtyvyys on Kuun pinnalla. | Arvioi ensin päässä, mitä suuruusluokkaa putoamiskiihtyvyys on Kuun pinnalla. | väärä sija | A |
| 16 | exercises/exercises.json: fy5-5-L3-03.text | Kumpi vetää Maata voimakkaammin, Aurinko vai Kuu, ja kuinka moninkertaisesti? | Kumpi vetää Maata voimakkaammin, Aurinko vai Kuu? Kuinka moninkertainen suurempi voima on pienempään verrattuna? | vertailukohta puuttuu | A |
| 17 | exercises/exercises.json: fy5-5-L3-04.text | Mallinna Maa pallosymmetrisenä pallona | Mallinna Maa pallosymmetrisenä kappaleena | toisto | A |
| 18 | exercises/exercises.json: fy5-5-L3-05.text | a) Laske ihmisen normaalikiihtyvyys pyörimisen takia ja vaa'an lukema newtoneina päiväntasaajalla. | a) Laske normaalikiihtyvyys, joka päiväntasaajalla seisovalla ihmisellä on Maan pyörimisen takia. Laske myös vaa'an lukema newtoneina. | irrallinen määrite, kaksi tehtävää sekaisin | A |
| 19 | exercises/solutions.md: fy5-5-L2-03 | Korkeus pinnasta on tämä etäisyys vähennettynä Maan säteellä. | Korkeus pinnasta saadaan, kun tästä etäisyydestä vähennetään Maan säde. | väärä rektio | A |
| 20 | exercises/solutions.md: fy5-5-L3-01 | on $\sqrt{81} = 9$ kertaa pidempi matka kuin Kuuhun | on $\sqrt{81} = 9$ kertaa niin pitkä matka kuin Kuuhun | "n kertaa" + komparatiivi on monitulkintainen | A |
| 21 | exercises/solutions.md: fy5-5-L3-02 | joten massa kasvaa säteen kuutiossa mutta nimittäjä vain neliössä. | joten massa on verrannollinen säteen kuutioon mutta nimittäjä vain säteen neliöön. | väärä sija | A |
| 22 | exercises/solutions.md: fy5-5-L3-02 | antavat $2^3 = 8$ kertaa suuremman massan | antavat $2^3 = 8$-kertaisen massan | "n kertaa" + komparatiivi on monitulkintainen | A |
| 23 | exercises/solutions.md: fy5-5-L3-03 | Aurinko vetää Maata noin $177$ kertaa voimakkaammin kuin Kuu | Aurinko vetää Maata voimalla, joka on noin $177$-kertainen Kuun vetovoimaan verrattuna | "n kertaa" + komparatiivi on monitulkintainen | A |
| 24 | exercises/solutions.md: fy5-5-L3-03 | Auringon massa on noin $27$ miljoonakertainen, mutta se on noin $390$ kertaa kauempana, mikä | Auringon massa on noin $27$ miljoonaa kertaa Kuun massa, mutta Aurinko on noin $390$ kertaa niin kaukana kuin Kuu, mikä | vertailukohta puuttuu, se epäselvä | A |
| 25 | exercises/solutions.md: fy5-5-L1-06 | koska sama voima vaikuttaa Maata noin $81$ kertaa kevyempään kappaleeseen | koska sama voima vaikuttaa kappaleeseen, jonka massa on noin $\tfrac{1}{81}$ Maan massasta | "n kertaa" + komparatiivi on monitulkintainen | A |
| 26 | exercises/solutions.md: fy5-5-L1-07 | Kumpikin muutos kerrotaan omalla kertoimellaan. | Voima kerrotaan kummankin muutoksen kertoimella. | voima kerrotaan, ei muutos | A |
| 27 | exercises/solutions.md: fy5-5-L2-05 | Kohdassa c selitetään, miksi Saturnuksen kenttä on silti lähes sama kuin Neptunuksen. | Kohdan c selitys on Järkevyys-kohdassa. | vastaus toistaa kysymyksen | A |
| 28 | exercises/solutions.md: fy5-5-L2-05 | koska massan kasvu kompensoituu suurella säteellä. | koska suuri säde kumoaa suuren massan vaikutuksen lähes kokonaan. | käännöksen makuinen | A |
| 29 | exercises/solutions.md: fy5-5-L2-06 | eli enintään noin $2{,}5\,\%$ keskiarvosta, mikä on pieni satunnaisvaihtelu kokeessa, | eli ne poikkeavat keskiarvosta enintään noin $2{,}5\,\%$. Se on pieni satunnaisvaihtelu kokeessa, | verbi puuttuu, merkitys väärä | A! |
| 30 | exercises/solutions.md: fy5-5-L3-04 | Lopuksi keskitiheys verrataan kuoren kivilajien tiheyksiin. | Lopuksi keskitiheyttä verrataan kuoren kivilajien tiheyksiin. | väärä sija | A |
| 31 | exercises/solutions.md: fy5-5-L1-09 | joten Marsissa astronautti painaa noin kaksi viidesosaa Maan painostaan. | joten astronautin paino Marsissa on noin kaksi viidesosaa hänen painostaan Maassa. | "Maan painostaan" harhauttaa | A |
| 32 | exercises/solutions.md: fy5-5-L2-10 | Kerroin $1{,}6$ on alle noin $3$ (raja $\sqrt{10} \approx 3{,}2$; luku | Kerroin $1{,}6$ on pienempi kuin raja $\sqrt{10} \approx 3{,}2$ (luku | "alle noin" epäselvä | A |
| 33 | kalvot.json: etaisyys.left[0].p | Lasketaan Maan vetämä voima ihmiseen ja satelliittiin. | Lasketaan voima, jolla Maa vetää ihmistä ja satelliittia. | voimaa ei vedetä | A! |
| 34 | kalvot.json: etaisyys.left[1].p | Kuinka suuri $r$ on ihmiselle? Entä satelliitille korkeudella $h$? | Kuinka suuri $r$ on, kun ihminen seisoo Maan pinnalla? Entä kun satelliitti on korkeudella $h$? | käännöslaina, vajaa kysymys | A |
| 35 | kalvot.json: esim.left[3].p | **b)** Kuinka monta prosenttia voima on siitä, mikä se olisi Maan pinnalla? | **b)** Kuinka monta prosenttia tämä voima on voimasta, jolla Maa vetäisi satelliittia Maan pinnalla? | kömpelö vertailu | A |

### fy5-6

| Id | Paikka | Nyt | Ehdotus | Syy | Luokka |
| --- | --- | --- | --- | --- | --- |
| 1 | inquiry.json: ennuste-2.choices[0].feedback | mutta sen massakin on yhtä monta kertaa suurempi | mutta sen massa on suurempi samassa suhteessa | "n kertaa" + komparatiivi on monitulkintainen | A |
| 2 | inquiry.json: data.question.solution | GPS-satelliitti on noin neljä kertaa kauempana Maan keskipisteestä kuin ISS | GPS-satelliitti on noin neljä kertaa niin kaukana Maan keskipisteestä kuin ISS | "n kertaa" + komparatiivi on monitulkintainen | A |
| 3 | inquiry.json: johtopaatos.model | Satelliittia pitää radallaan Maan gravitaatiovoima, joka on ainoa ja siis kokonaisvoima: | Satelliittia pitää radallaan Maan gravitaatiovoima, joka on ainoa voima ja siis kokonaisvoima: | sana voima puuttuu | A |
| 4 | inquiry.json: johtopaatos.model | Koska molemmat ovat verrannollisia massaan, massa ei vaikuta ratanopeuteen. | Koska sekä gravitaatiovoima että ympyräliikkeen vaatima voima ovat verrannollisia massaan, massa ei vaikuta ratanopeuteen. | "molemmat" ilman viittauskohdetta | A |
| 5 | inquiry.json: johtopaatos.criteria[0] | Vastaus kertoo, että liian pienellä nopeudella | Kerroin, että liian pienellä nopeudella | vastaus tekijänä; muissa luvuissa "Kerroin" | A |
| 6 | inquiry.json: johtopaatos.criteria[2] | Vastaus kertoo, että massa ei muuttanut | Kerroin, että massa ei muuttanut | vastaus tekijänä; muissa luvuissa "Kerroin" | A |
| 7 | inquiry.json: johtopaatos.criteria[3] | Vastaus nimeää gravitaatiovoiman ainoaksi voimaksi, joka toimii | Nimesin gravitaatiovoiman ainoaksi voimaksi, joka toimii | vastaus tekijänä; muissa luvuissa "Kerroin" | A |
| 8 | inquiry.json: tarkistus-1.prompt | Miten B:n ratanopeus vertautuu A:n ratanopeuteen? | Kuinka suuri B:n ratanopeus on A:n ratanopeuteen verrattuna? | käännöslaina | A |
| 9 | inquiry.json: tarkistus-1.choices[0].feedback; myös tarkistus-1.choices[1].feedback: 'pienentää nopeutta tekijällä' | nopeus muuttuu tekijällä $\tfrac{1}{\sqrt{4}} = \tfrac{1}{2}$. | B:n nopeus on $\tfrac{1}{\sqrt{4}} = \tfrac{1}{2}$ A:n nopeudesta. | käännöslaina "muuttuu tekijällä" | A |
| 10 | lesson.md: Geostationaarinen rata | ja lautasantennin voi suunnata siihen kerran. | ja lautasantenni tarvitsee suunnata siihen vain kerran. | sana vain puuttuu, merkitys epäselvä | A |
| 11 | lesson.md: Painottomuus; myös lesson.md Tiivistelmä; kalvot.json slides[12]<painottomuus>.left[0].p | **Painottomuus on tuettomuutta ja yhteistä vapaata putoamista: | **Painottomuus tarkoittaa, että kappaletta ei tue mikään ja se putoaa vapaasti yhdessä ympäristönsä kanssa: | keinotekoinen määritelmä | B |
| 12 | lesson.md: Painottomuus | lentokoneessa, joka lentää moottorit säädettyinä heittoliikkeen rataa. | lentokoneessa, joka lentää heittoliikkeen rataa moottorien teho sopivasti säädettynä. | epäselvä määrite | A |
| 13 | lesson.md: Milloin ympyrämalli pätee; myös exit-ticket.json [1].a: 'ei ole sen radan ympyräradan nopeus' | satelliitin nopeus on juuri sen radan säteen ympyräradan nopeus, jolloin | satelliitin nopeus on juuri se, jonka ympyrärata tällä etäisyydellä vaatii, jolloin | genetiiviketju, vaikea ymmärtää | A! |
| 14 | lesson.md: Yleinen virhekäsitys | suurempi massa saa suuremman gravitaatiovoiman, mutta se tarvitsee myös suuremman voiman kääntyäkseen, | raskaampaan satelliittiin vaikuttaa suurempi gravitaatiovoima, mutta se tarvitsee myös suuremman voiman kääntyäkseen, | massa ei "saa" voimaa | A |
| 15 | exercises/exercises.json: fy5-6-L1-06.choices[1].text; myös exercises/solutions.md fy5-6-L1-06: 'Keskipakovoima' | asemaa ulospäin vetävä keskipakovoima | asemaa ulospäin vetävä keskipakoisvoima | termi vaihtelee luvussa | A |
| 16 | exercises/exercises.json: fy5-6-L1-06.choices[3].feedback | Suuri vauhti ei kumoa gravitaatiota vaan estää putoamasta Maahan: | Suuri vauhti ei kumoa gravitaatiota vaan estää asemaa putoamasta Maahan: | tekijä puuttuu | A |
| 17 | exercises/exercises.json: fy5-6-L1-10.text | Kuinka suuri on Maan kiihtyvyys ympyräradan mallilla? | Kuinka suuri Maan kiihtyvyys on ympyräradan mallin mukaan? | väärä sija | A |
| 18 | exercises/exercises.json: fy5-6-L1-12.text | Arvioi ensin päässä, minkä suuruusluokan gravitaatiovoimalla Maa vetää Kuuta puoleensa. | Arvioi ensin päässä, mitä suuruusluokkaa on gravitaatiovoima, jolla Maa vetää Kuuta puoleensa. | kankea määrite | A |
| 19 | exercises/exercises.json: fy5-6-L2-08.text | Kuinka monta kertaa suurempi olisi ympyräradan ratanopeus pienimmällä etäisyydellä kuin suurimmalla, jos kappale kiertäisi Aurinkoa ympyrärataa, jonka säde on kyseinen etäisyys? | Ajattele kahta kappaletta, jotka kiertävät Aurinkoa ympyrärataa. Toisen radan säde on komeetan pienin etäisyys ja toisen radan säde komeetan suurin etäisyys. Kuinka moninkertainen lähempänä kiertävän kappaleen ratanopeus on kauempana kiertävän ratanopeuteen verrattuna? | ehto lopussa, tehtävä epäselvä | A! |
| 20 | exercises/exercises.json: fy5-6-L3-03.text | ja Maan muoto oletetaan pallon muotoiseksi. | ja Maa oletetaan pallon muotoiseksi. | muoto ei ole muotoinen | A |
| 21 | exercises/exercises.json: fy5-6-L3-05.text | ennen kuin satelliitit ovat ensimmäisen kerran uudelleen samalla suoralla Maan keskipisteen kanssa samalla puolella? | ennen kuin satelliitit ovat seuraavan kerran samalla suoralla Maan keskipisteen kanssa ja samalla puolella Maata? | "ensimmäisen kerran uudelleen", vajaa loppu | A |
| 22 | exercises/solutions.md: fy5-6-L1-03 | Satelliitti on noin $6{,}6$ kertaa kauempana Maan keskipisteestä kuin maanpinta | Satelliitti on noin $6{,}6$ kertaa niin kaukana Maan keskipisteestä kuin maanpinta | "n kertaa" + komparatiivi on monitulkintainen | A |
| 23 | exercises/solutions.md: fy5-6-L1-04 | Kuu on noin $57$ kertaa kauempana kuin ISS | Kuu on noin $57$ kertaa niin kaukana Maan keskipisteestä kuin ISS | "n kertaa" + komparatiivi on monitulkintainen | A |
| 24 | exercises/solutions.md: fy5-6-L3-02 | Kaksi nopeutta on lähes yhtä suuria ja niiden erotus on | Nopeudet ovat lähes yhtä suuret, ja niiden erotus on | kömpelö, pilkku puuttuu | A |
| 25 | exercises/solutions.md: fy5-6-L3-03 | on noin $17$ kertaa pidempi, joten painottomuudesta | on noin $17$-kertainen, joten painottomuudesta | "n kertaa" + komparatiivi on monitulkintainen | A |
| 26 | exercises/solutions.md: fy5-6-L2-05 | $1883 : 421{,}7 \approx 4{,}47$ kertaa kauempana kuin Io, ja sen kiertoaika on $4{,}47^{1{,}5} \approx 9{,}4$ kertaa pidempi, | $1883 : 421{,}7 \approx 4{,}47$ kertaa niin kaukana kuin Io, ja sen kiertoaika on $4{,}47^{1{,}5} \approx 9{,}4$-kertainen, | "n kertaa" + komparatiivi on monitulkintainen | A |
| 27 | exercises/solutions.md: fy5-6-L2-06 | Satelliitin B säde on A:n sädettä $7571 : 6771 \approx 1{,}118$ kertaa suurempi | Satelliitin B radan säde on $7571 : 6771 \approx 1{,}118$-kertainen A:n radan säteeseen verrattuna | "n kertaa" + komparatiivi on monitulkintainen | A |
| 28 | exercises/solutions.md: fy5-6-L2-07 | ja voima on neljä kertaa suurempi raskaammalla | ja raskaampaan satelliittiin vaikuttava voima on nelinkertainen | "n kertaa" + komparatiivi on monitulkintainen | A |
| 29 | exercises/solutions.md: fy5-6-L3-04 | Vertailu on perustelu: kun säde kasvaa | Sama näkyy vertaamalla planeettoja c ja d: kun säde kasvaa | merkityksetön johdanto | A |
| 30 | exercises/solutions.md: fy5-6-L3-04 | ja listattu $7{,}82\,\text{d}$ on tästä likimain puolet, | ja taulukon arvo $7{,}82\,\text{d}$ on tästä likimain puolet, | käännöslaina "listattu" | A |
| 31 | exercises/solutions.md: fy5-6-L3-05 | b) aika $t$ seuraavaan samalle suoralle tuloon tunteina, | b) aika $t$ tunteina, jonka kuluttua satelliitit ovat seuraavan kerran samalla suoralla, | substantiivityyli | A |
| 32 | exercises/solutions.md: fy5-6-L3-05 | Alempi satelliitti A kiertää nopeammin ja kiertää kierroksen verran enemmän kuin B, kun satelliitit ovat ensimmäisen kerran taas samalla suoralla samalla puolella. | Alempi satelliitti A kiertää nopeammin. Satelliitit ovat seuraavan kerran samalla suoralla ja samalla puolella Maata, kun A on kiertänyt yhden kierroksen enemmän kuin B. | toisto, vaikea hahmottaa | A |
| 33 | exercises/solutions.md: fy5-6-L1-10 | $9{,}81\,\text{m/s}^2$, ja Aurinko on hyvin kaukana. | $9{,}81\,\text{m/s}^2$, koska Aurinko on hyvin kaukana. | syysuhde puuttuu | A |
| 34 | exercises/solutions.md: fy5-6-L1-11 | Kuun gravitaatiovoima massaltaan $m$ olevaan luotaimeen on $F = \gamma \tfrac{Mm}{r^2}$, | Luotaimeen, jonka massa on $m$, vaikuttaa Kuun gravitaatiovoima $F = \gamma \tfrac{Mm}{r^2}$, | raskas määrite | A |
| 35 | exercises/solutions.md: fy5-6-L2-08 | Etäisyys on suurimmillaan noin $60$ kertaa pienin, | Suurin etäisyys on noin $60$ kertaa pienin etäisyys, | vajaa vertailu | A |
| 36 | exercises/solutions.md: fy5-6-L2-08 | kuten kaavasta $v \propto \tfrac{1}{\sqrt{r}}$ pitääkin. | kuten kaavan $v \propto \tfrac{1}{\sqrt{r}}$ mukaan pitääkin. | väärä sija | A |
| 37 | exercises/solutions.md: fy5-6-L1-12 | että jokainen tekijä on oikeaa kymmenpotenssia ja etäisyys on muunnettu metreiksi. | että jokaisen tekijän kymmenpotenssi on oikein ja etäisyys on muunnettu metreiksi. | väärä rakenne | A |
| 38 | exercises/solutions.md: fy5-6-L1-12 | Kerroin $1{,}98$ on alle noin $3$ (raja $\sqrt{10} \approx 3{,}2$; luku | Kerroin $1{,}98$ on pienempi kuin raja $\sqrt{10} \approx 3{,}2$ (luku | "alle noin" epäselvä | A |
| 39 | kalvot.json: painottomuus.left[1].p | Vaikuttaa vain gravitaatio, ja kappale putoaa samalla kiihtyvyydellä kuin ympäristönsä. | Kappaleeseen vaikuttaa vain gravitaatio, ja se putoaa samalla kiihtyvyydellä kuin ympäristönsä. | vaikutuksen kohde puuttuu | A |

### fy5-7

| Id | Paikka | Nyt | Ehdotus | Syy | Luokka |
| --- | --- | --- | --- | --- | --- |
| 1 | inquiry.json: ennuste-1.choices[1].feedback | ja käyrä käy pisteiden yli ja ali kaksinkertaisena. | ja käyrän huiput ja pohjat ovat kaksi kertaa niin kaukana tasapainoasemasta kuin pisteiden. | kömpelö, vaikea hahmottaa | A |
| 2 | inquiry.json: ennuste-2.choices[0].feedback | Yksi värähdys kestää kaksi kertaa kauemmin, joten | Yksi värähdys kestää kaksi kertaa niin kauan, joten | "n kertaa" + komparatiivi on monitulkintainen | A |
| 3 | inquiry.json: ennuste-2.choices[1].text | täysiä värähdyksiä mahtuu väliin kaksi kertaa enemmän | täysiä värähdyksiä mahtuu väliin kaksi kertaa niin monta | "n kertaa" + komparatiivi on monitulkintainen | A |
| 4 | inquiry.json: ennuste-2.choices[2].text | Huiput nousevat kaksi kertaa korkeammalle | Huiput nousevat kaksi kertaa niin korkealle | "n kertaa" + komparatiivi on monitulkintainen | A |
| 5 | inquiry.json: simulaatio.howto | *Käynnistä* toistaa mittauksen $5\,\text{s}$: punnus liikkuu kuten mittauksessa, sininen kolmio sen vieressä näyttää mallin poikkeaman, ja katkoviiva kulkee kuvaajassa samaa hetkeä. | *Käynnistä* toistaa $5\,\text{s}$ pitkän mittauksen: punnus liikkuu kuten mittauksessa, sininen kolmio sen vieressä näyttää mallin poikkeaman, ja kuvaajassa liikkuva katkoviiva näyttää, mikä hetki on menossa. | väärä sija, "kulkee samaa hetkeä" | A |
| 6 | inquiry.json: koe-1.intro | Mallin jaksonaika on aineiston oikea $1{,}60\,\text{s}$ ja pysyy vakiona. | Mallin jaksonaika on sama kuin aineiston, $1{,}60\,\text{s}$, ja se pysyy vakiona. | "aineiston oikea" epäluonnollinen | A |
| 7 | inquiry.json: koe-2.intro | Muuta vain mallin jaksonaikaa ja kirjaa ainakin arvot $0{,}80\,\text{s}$ ja $1{,}60\,\text{s}$. | Muuta vain mallin jaksonaikaa. Kirjaa täysien värähdysten määrä $N$ ja sovitusvirhe $d$ ainakin jaksonajoilla $0{,}80\,\text{s}$ ja $1{,}60\,\text{s}$. | ei kerro, mitä kirjataan | A! |
| 8 | inquiry.json: koe-3.question.hints[1] | Lue kuvaajasta, missä kohdassa pisteet ohittavat tasapainoaseman ylöspäin toisen kerran. Se on yhden täyden värähdyksen kesto. | Lue kuvaajasta, millä hetkellä pisteet ohittavat tasapainoaseman seuraavan kerran ylöspäin hetken $0$ jälkeen. Tämä aika on yhden täyden värähdyksen kesto. | "toisen kerran" monitulkintainen, viittaus | A |
| 9 | inquiry.json: koe-3.question.solution | Paras sovitus on se mallin jaksonaika, jolla $d$ on pienin, kun amplitudikin on säädetty sopivaksi. | Paras jaksonaika on se, jolla $d$ on pienin, kun amplitudikin on säädetty sopivaksi. | sovitus ei ole jaksonaika | A |
| 10 | inquiry.json: johtopaatos.criteria[0] | että paras amplitudi on tasapainoasemasta huippuun | että amplitudi luetaan tasapainoasemasta huippuun | verbi puuttuu | A |
| 11 | inquiry.json: siirto.solution | jolloin se ohitti tasapainoaseman positiiviseen suuntaan ylöspäin. | jolloin se ohitti tasapainoaseman positiiviseen suuntaan eli ylöspäin. | "eli" puuttuu | A |
| 12 | inquiry.json: tarkistus-1.choices[3].feedback | Kumpikin luku on kaksinkertainen tai puolikas oikeasta. | Kumpikin luku on väärin: amplitudi on kaksinkertainen ja jaksonaika puolet oikeasta. | epäselvä, kömpelö | A |
| 13 | inquiry.json: tarkistus-2.solution | ohittaa tasapainoaseman ylöspäin seuraavan kerran hetkinä $1{,}8\,\text{s}$, $3{,}6\,\text{s}$ ja $5{,}4\,\text{s}$. | ohittaa tasapainoaseman sen jälkeen ylöspäin hetkillä $1{,}8\,\text{s}$, $3{,}6\,\text{s}$ ja $5{,}4\,\text{s}$. | "seuraavan kerran" ja kolme hetkeä | A |
| 14 | lesson.md: Värähtelyn suureet: jaksonaika, taajuus ja amplitudi; myös kalvot.json otsikko.notes: "miten keinun liikkeen voisi kertoa muutamalla luvulla?"; kalvot.json yhteenveto.title: "Millä luvuilla keinun liikkeen voi kertoa?" | keinuvan lapsen liikkeen voi kertoa muutamalla luvulla | keinuvan lapsen liikettä voi kuvata muutamalla luvulla | liikettä kuvataan, ei kerrota | A |
| 15 | lesson.md: Ydinajatus | ja toinen suunta valitaan positiiviseksi, jousen punnukselle esimerkiksi ylöspäin. | ja toinen suunta valitaan positiiviseksi, jousessa riippuvalla punnuksella esimerkiksi suunta ylöspäin. | väärä sija, puuttuva sana | A |
| 16 | exercises/exercises.json: fy5-7-L1-07.mistakes[0].feedback | Mitä laskutoimitus tarkoittaa yksiköinä? | Minkä yksikön laskusi antaa tulokselle? | epäselvä kysymys | B |
| 17 | exercises/exercises.json: fy5-7-L1-08.choices[0].feedback | värähdyksiä tulee kaksi kertaa enemmän sekunnissa | värähdyksiä tulee sekunnissa kaksi kertaa niin monta | "n kertaa" + komparatiivi on monitulkintainen | A |
| 18 | exercises/exercises.json: fy5-7-L2-05.text | ja kuvaajan peräkkäisten huippujen ajat luettiin taulukkoon | ja kuvaajan peräkkäisten huippujen ajat kirjattiin taulukkoon | ei "lueta taulukkoon" | A |
| 19 | exercises/exercises.json: fy5-7-L3-02.mistakes[0].feedback | vaihekulma on radiaaneina. | sinin argumentti on radiaaneina. | outo termi, muualla argumentti | B |
| 20 | exercises/exercises.json: fy5-7-L3-06.text | Valitse positiivinen suunta alaspäin. | Valitse suunta alaspäin positiiviseksi. | väärä rakenne | B |
| 21 | exercises/solutions.md: fy5-7-L1-06 | joten jaksonajaltaan tunnettu punnus A tekee neljä värähdystä sekunnissa | joten punnus A, jonka jaksonaika tunnetaan, tekee neljä värähdystä sekunnissa | "jaksonajaltaan tunnettu" kömpelö | A |
| 22 | exercises/solutions.md: fy5-7-L1-08 | Se ei myöskään kasva sillä perusteella, että värähdyksiä on enemmän, koska jaksonaika on yhden värähdyksen kesto eikä kaikkien yhteenlaskettu aika. | Jaksonaika ei myöskään kasva siksi, että värähdyksiä on enemmän: se on yhden värähdyksen kesto eikä kaikkien yhteenlaskettu aika. | epäselvä "se", kömpelö | A |
| 23 | exercises/solutions.md: fy5-7-L2-06 | Käsin ajanotossa virhe on samaa suuruusluokkaa | Kun aika otetaan käsin, virhe on samaa suuruusluokkaa | "käsin ajanotossa" ei suomea | A |
| 24 | exercises/solutions.md: fy5-7-L2-07 | Täysi jakso mitataan saman suuntaisten ohitusten väliltä. | Täysi jakso mitataan samansuuntaisten ohitusten väliltä. | yhdyssana | A |
| 25 | exercises/solutions.md: fy5-7-L2-07 | Ylöspäin ohitukset ovat hetkinä | Ohitukset ylöspäin tapahtuvat hetkillä | kömpelö rakenne | A |
| 26 | exercises/solutions.md: fy5-7-L3-02 | ja vaakasuora valo heittää seinälle sen korkeuden akselin tasosta. | ja vaakasuorassa valossa napin varjo osuu seinällä samalle korkeudelle kuin nappi. | valo ei heitä korkeutta | A |
| 27 | exercises/solutions.md: fy5-7-L3-02 | joten varjo on yhtä suuri kuin napin korkeus akselin tasosta. | joten varjon etäisyys keskikohdasta on yhtä suuri kuin napin korkeus akselin tasosta. | virke sanoo väärän asian | A! |
| 28 | exercises/solutions.md: fy5-7-L3-05 | koska jaksonaika $1{,}6\,\text{s}$ on luettu taulukosta $0{,}2\,\text{s}$:n välein ja ennuste on ekstrapolointia. $D$ kelpaa sekä $40{,}0\,\text{cm}$ että $40{,}1\,\text{cm}$. | koska jaksonaika $1{,}6\,\text{s}$ on luettu taulukosta, jossa ajat ovat $0{,}2\,\text{s}$:n välein, ja ennuste on ekstrapolointia. $D$:n arvoksi kelpaa sekä $40{,}0\,\text{cm}$ että $40{,}1\,\text{cm}$. | puuttuvat sanat | A |

### fy5-8

| Id | Paikka | Nyt | Ehdotus | Syy | Luokka |
| --- | --- | --- | --- | --- | --- |
| 1 | inquiry.json: hook.text | Lyhyt veto lähettää kuulan hiljalleen, pitkä veto niin kovaa, että kuula kiertää koko kentän. | Lyhyt veto lähettää kuulan liikkeelle hitaasti, pitkä veto niin kovaa, että kuula kiertää koko kentän. | "hiljalleen" = vähitellen | A |
| 2 | inquiry.json: hook.question (2 kohtaa); myös inquiry.json reflect.prompt (sama kysymys) | ja kuinka paljon enemmän energiaa jouseen varastoituu, kun puristusmatka kaksinkertaistuu? | ja kuinka moninkertaiseksi jousen energia kasvaa, kun puristusmatka kaksinkertaistuu? | kysytään kerrointa, ei erotusta | A |
| 3 | inquiry.json: exp-1.intro | Katso kunkin kohdalla, mihin suuntaan nuolet osoittavat. | Katso jokaisessa kohdassa, mihin suuntaan voimanuolet osoittavat. | epäselvä viittaus | A |
| 4 | inquiry.json: exp-3.intro | Vertaa lopuksi, minkä jousen voima on samalla venymällä suurin. | Vertaa lopuksi voimia: millä jousella voima on samalla venymällä suurin? | "vertaa, minkä" väärä rakenne | A |
| 5 | inquiry.json: exp-3.question.hints[0] | Mitä kuvaajan pystyakselin voima $F_\text{v}$ ja venymä $x$ kertovat jousivakiosta? | Miten jousivakio lasketaan, kun tunnetaan venyttävä voima $F_\text{v}$ ja venymä $x$? | vihjeen kysymys epäselvä | A |
| 6 | inquiry.json: johtopaatos.criteria[0] | Vastaus kertoo, että jousen voima osoittaa sekä venytettynä että puristettuna kohti tasapainoasemaa, ja käyttää taulukon etumerkkejä perusteluna. | Kerroin, että jousen voima osoittaa kohti tasapainoasemaa sekä venytettynä että puristettuna, ja perustelin sen taulukon etumerkeillä. | vastaus tekijänä, luvussa 7 "Kerroin" | A |
| 7 | inquiry.json: johtopaatos.criteria[1] | Vastaus kertoo, että kaksinkertainen poikkeama antaa kaksinkertaisen voiman, ja nimeää taulukosta lukuparin, joka sen osoittaa. | Kerroin, että kaksinkertainen poikkeama antaa kaksinkertaisen voiman, ja mainitsin taulukosta lukuparin, joka osoittaa sen. | vastaus tekijänä | A |
| 8 | inquiry.json: johtopaatos.criteria[2] | Vastaus kertoo, että kaksinkertainen venymä antaa nelinkertaisen energian, ja liittää sen kuvaajan kolmion pinta-alaan. | Kerroin, että kaksinkertainen venymä antaa nelinkertaisen energian, ja perustelin sen kuvaajan kolmion pinta-alalla. | vastaus tekijänä | A |
| 9 | inquiry.json: check-3.prompt | Lattian liukukitka laatikkoon on $18\,\text{N}$ | Lattian laatikkoon kohdistama liukukitka on $18\,\text{N}$ | "liukukitka laatikkoon" puutteellinen | A |
| 10 | lesson.md: Jousi palauttaa kohti tasapainoasemaa | Kun kappale on poikkeamassa, jousi vetää tai työntää sen takaisin. | Kun kappale on siirtynyt pois tasapainoasemasta, jousi vetää tai työntää sitä takaisin. | "on poikkeamassa" ei suomea | A |
| 11 | lesson.md: Harmoninen voima | joten siellä palauttava voima on jousen voiman ja painon summa | joten silloin palauttava voima on jousen voiman ja painon summa | epäselvä "siellä" | A |
| 12 | lesson.md: Jousen voima ja jousta venyttävä voima | Kun kärryä pidetään paikallaan poikkeamassa $x$, käsi vetää | Kun kärryä pidetään paikallaan kohdassa $x$, käsi vetää | "poikkeamassa x" epäluonnollinen | A |
| 13 | lesson.md: Kaava: Harmoninen voima | Auton jousituksen jousi voi olla kymmeniä kilonewtoneita metriä kohti, lelun jousi vain muutamia newtoneita metriä kohti. | Auton jousituksen jousella jousivakio voi olla kymmeniä kilonewtoneita metriä kohti, lelun jousella vain muutamia newtoneita metriä kohti. | jousi ei ole kilonewtoneita | A |
| 14 | lesson.md: Jousen potentiaalienergia | energia on $3^2 = 9$ kertaa suurempi | energia on $3^2 = 9$-kertainen | "n kertaa" + komparatiivi on monitulkintainen | A |
| 15 | lesson.md: Yleinen virhekäsitys | Toinen virhe on lukea lausekkeen $F = -kx$ miinusmerkki niin, että voima olisi aina negatiivinen tai pieni. | Toinen virhe on tulkita lausekkeen $F = -kx$ miinusmerkki niin, että voima olisi aina negatiivinen tai pieni. | väärä verbi | A |
| 16 | exercises/exercises.json: fy5-8-L1-03.mistakes[0].feedback (4 kohtaa); myös exercises.json L2-02, L2-04 ja L3-02 (sama palaute) | onko siinä kaikki kertoimet mukana? | ovatko siinä kaikki kertoimet mukana? | kongruenssi | B |
| 17 | exercises/exercises.json: fy5-8-L1-04.text | Kuvaajassa on jousta venyttävä voima $F_\text{v}$ jousen venymän $x$ funktiona. | Kuvaaja esittää jousta venyttävää voimaa $F_\text{v}$ jousen venymän $x$ funktiona. | kuten ke1-7 kohta 20 | A |
| 18 | exercises/exercises.json: fy5-8-L1-06.choices[3].feedback | jousen aine alkaa venyä eri tavalla tai jäädä pysyvästi vääntyneeksi, eikä mittauspisteiden suora enää jatku. | jousi alkaa venyä eri tavalla tai sen muoto muuttuu pysyvästi, eivätkä mittauspisteet enää osu suoralle. | kömpelö, käännösmäinen | A |
| 19 | exercises/exercises.json: fy5-8-L1-07.choices[0].feedback (2 kohtaa) | venytys tehdään myös kaksi kertaa pidemmällä matkalla | myös venytysmatka on kaksinkertainen | "n kertaa" + komparatiivi on monitulkintainen | A |
| 20 | exercises/exercises.json: fy5-8-L1-08.text | Kuvaajassa on kahden jousen A ja B venymä ja jousta venyttävä voima. Lue kuvaajasta jousen B suoran (katkoviiva) kaksi pistettä. | Kuvaaja esittää jousia A ja B venyttävää voimaa venymän funktiona. Lue kuvaajasta kaksi pistettä jousen B suoralta (katkoviiva). | väärä sanajärjestys, epätarkka | A |
| 21 | exercises/exercises.json: fy5-8-L2-04.text | Kahden jousen A ja B jousta venyttävät voimat on esitetty venymän funktiona samassa kuvaajassa. | Samassa kuvaajassa on esitetty jousia A ja B venyttävät voimat venymän funktiona. | "jousen jousta venyttävät" kömpelö | A |
| 22 | exercises/exercises.json: fy5-8-L2-06.text | Mikä opiskelijan laskussa on virhe? | Mikä virhe opiskelijan laskussa on? | sanajärjestys | A |
| 23 | exercises/exercises.json: fy5-8-L2-07.text | Kaksi jousta venytetään kumpikin levossa samalla jousta venyttävällä voimalla $12\,\text{N}$. | Kahta jousta venytetään: kumpaakin venyttää yhtä suuri voima $12\,\text{N}$, ja jouset ovat levossa. | vaikeaselkoinen virke, väärä sija | A! |
| 24 | exercises/exercises.json: fy5-8-L3-01.text | jouset puristuvat lisää $3{,}0\,\text{cm}$. | jouset puristuvat $3{,}0\,\text{cm}$ lisää. | sanajärjestys | A |
| 25 | exercises/solutions.md: fy5-8-L1-01 | eli tässä jousen suuntaan takaisin laitetta kohti. Suuruuteen riittää lausekkeen itseisarvo. | eli tässä takaisin laitetta kohti. Voiman suuruus on lausekkeen itseisarvo. | kömpelö, epäselvä | A |
| 26 | exercises/solutions.md: fy5-8-L1-04 (2 kohtaa); myös solutions.md L1-08; L2-04 ("joilla kuvaajan arvot voi lukea") | kaksi merkitsevää numeroa, joilla kuvaajan ruudukon arvot voi lukea. | kaksi merkitsevää numeroa, koska kuvaajan arvot voi lukea sillä tarkkuudella. | "numeroa, joilla voi lukea" | A |
| 27 | exercises/solutions.md: fy5-8-L2-04 | Potentiaalienergia on venyttävän voiman työ, eli kuvaajan ja $x$-akselin väliin jäävä kolmio venymään $0{,}080\,\text{m}$ asti. | Potentiaalienergia on venyttävän voiman työ eli sen kolmion pinta-ala, joka jää kuvaajan ja $x$-akselin väliin venymään $0{,}080\,\text{m}$ asti. | energia ei ole kolmio | A |
| 28 | exercises/solutions.md: fy5-8-L3-01 | Kymmenien kilonewtonien jousivakio metriä kohti on tavallinen auton jousituksessa. | Auton jousituksessa jousivakio on tavallisesti kymmeniä kilonewtoneita metriä kohti. | sanajärjestys rikki | A |
| 29 | exercises/solutions.md: fy5-8-L1-08 | joissa suora leikkaa kokonaisen newtonin ja venymän ruudukkoviivan. | joissa suora kulkee ruudukon viivojen risteyskohdan kautta. | vaikeaselkoinen | A |
| 30 | exercises/solutions.md: fy5-8-L1-08 | Tarkistus ruudukon pisteestä $(0{,}04\,\text{m};\ 1{,}0\,\text{N})$ origon kautta: | Tarkistus origon ja ruudukon pisteen $(0{,}04\,\text{m};\ 1{,}0\,\text{N})$ avulla: | epäselvä sija | A |
| 31 | kalvot.json: harmoninen.left[3].p | Voimassa, kun jousta ei venytetä eikä puristeta liikaa. | Pätee, kun jousta ei venytetä eikä puristeta liikaa. | laki pätee, "voimassa" sekoittaa | A |
| 32 | kalvot.json: esim2.left[1].p | Kuinka suuri on jousen voiman suuruus? | Kuinka suuri jousen voima on? | toisto suuri/suuruus | A |

### fy5-9

| Id | Paikka | Nyt | Ehdotus | Syy | Luokka |
| --- | --- | --- | --- | --- | --- |
| 1 | inquiry.json: ennuste-1.choices[0].feedback | Matka kyllä kaksinkertaistuu, mutta niin kasvaa myös suurin nopeus | Matka kyllä kaksinkertaistuu, mutta samoin kaksinkertaistuu suurin nopeus | "niin kasvaa" ei viittaa oikein | A |
| 2 | inquiry.json: ennuste-2.choices[1].text | koska raskas kuula on hidas liikkeelle ja pysähtymään. | koska raskas kuula lähtee liikkeelle ja pysähtyy hitaammin. | ei suomen rakenne | A |
| 3 | inquiry.json: ennuste-2.choices[1].feedback | Suurempi hitaus on totta, mutta myös palauttava voima, painon radan suuntainen komponentti, kasvaa massan mukana. | Raskaamman kuulan hitaus on kyllä suurempi, mutta myös palauttava voima eli painon radan suuntainen komponentti kasvaa massan mukana. | "hitaus on totta" kömpelö | A |
| 4 | inquiry.json: simulaatio.howto | merkintä $T$ näyttää kahden viimeisimmän saman puolen ääriasennon välin. | merkintä $T$ näyttää ajan, joka kului kahden viimeisimmän samalla puolella olleen ääriasennon välillä. | raskas substantiiviketju | A |
| 5 | inquiry.json: simulaatio.howto | Kankaan alla oleva palkki | Kuvan alla oleva palkki | "kangas" on käännös sanasta canvas | A! |
| 6 | inquiry.json: simulaatio.model | joten pienen kulman likimääräisyyttä ei ole tehty. | joten laskussa ei käytetä pienten kulmien likiarvoa. | likimääräisyyttä ei "tehdä" | A |
| 7 | inquiry.json: koe-1.intro | Käynnistä välillä ja katso, kuinka pitkä jakso on kuvaajassa. | Käynnistä liike jokaisella amplitudilla ja katso kuvaajasta, kuinka pitkä jakso on. | puuttuva objekti | A |
| 8 | inquiry.json: avoin-1.criteria[0] | Vastaus sisältää ennusteen, yhden muutettavan suureen ja ne suureet, jotka pidetään samoina. | Kirjoitin ennusteen ja kerroin, mitä yhtä suuretta muutin ja mitkä suureet pidin samoina. | vastaus tekijänä, muualla "Kerroin" | B |
| 9 | inquiry.json: avoin-1.criteria[2] | Vastaus vertaa tulosta ennusteeseen ja kertoo, miten jaksonaika riippuu valitusta suureesta. | Vertasin tulosta ennusteeseen ja kerroin, miten jaksonaika riippuu valitsemastani suureesta. | vastaus tekijänä | B |
| 10 | inquiry.json: avoin-1.criteria[3] | Vastaus ehdottaa, miten tuloksen voisi tarkistaa oikealla jousella. | Ehdotin, miten tuloksen voisi tarkistaa oikealla jousella. | vastaus tekijänä | B |
| 11 | inquiry.json: pohdi.prompt | Vertaa ennusteitasi kokeiden mallin arvoihin ja kaavoihin | Vertaa ennusteitasi kokeissa kirjaamiisi arvoihin ja kaavoihin | "kokeiden mallin arvoihin" epäselvä | A |
| 12 | inquiry.json: mittaus.text | Kello alkoi ja pysähtyi, kun punnus ohitti tasapainoaseman samaan suuntaan liikkuen, koska siinä kohdassa punnus liikkuu nopeimmin | Hän käynnisti ja pysäytti kellon, kun punnus ohitti tasapainoaseman samaan suuntaan liikkuen, koska siinä kohdassa punnus liikkuu nopeimmin | kello ei ala itse | A |
| 13 | inquiry.json: mittaus.text; myös inquiry.json mittaus.question.solution "käsin ajanoton epävarmuus", epavarmuus.choices[2].feedback "käsin ajanotossa"; lesson.md "kuin käsin ajanoton epävarmuus"; solutions.md L2-07 "käsin ajanoton epävarmuus" (-> käsin tehdyn ajanoton) | Käsin ajanoton epävarmuus on noin $0{,}2\,\text{s}$, vaikka kello näyttää sadasosat. | Kun aika otetaan käsin, epävarmuus on noin $0{,}2\,\text{s}$, vaikka kello näyttää sadasosat. | "käsin ajanotto" ei suomea | A |
| 14 | inquiry.json: epavarmuus.prompt | Kuinka suuri on hänen jaksonaikansa epävarmuus verrattuna kymmenen jakson mittaukseen? | Kuinka suuri on hänen mittaamansa jaksonajan epävarmuus, kun sitä verrataan kymmenen jakson mittaukseen? | "hänen jaksonaikansa" väärä omistaja | A |
| 15 | inquiry.json: siirto.hints[0] | Miksi jousen jaksonaika toimii painottomuudessakin, vaikka paino ei? | Miksi massan voi mitata jousen avulla painottomassakin tilassa, vaikka vaaka ei siellä toimi? | jaksonaika tai paino ei "toimi" | A |
| 16 | inquiry.json: tarkistus-3.criteria[1] | Kirjoitan energian säilymisen yhtälön tai sanallisen vastineen. | Kirjoitan energian säilymisen yhtälönä tai sanoin. | kankea ilmaus | A |
| 17 | lesson.md: Miksi amplitudi ei muuta jaksonaikaa | ja samassa ajassa kaksinkertainen kiihtyvyys kasvattaa nopeutta kaksinkertaisesti. | ja kaksinkertaisella kiihtyvyydellä nopeus kasvaa samassa ajassa kaksi kertaa niin paljon. | kömpelö adverbi | A |
| 18 | lesson.md: Matemaattinen heiluri; myös solutions.md L2-07 "palauttava voima jää harmonista pienemmäksi" | palauttava voima jää harmonista pienemmäksi ja jaksonaika kasvaa hieman. | palauttava voima jää pienemmäksi kuin harmoninen voima ja jaksonaika kasvaa hieman. | puuttuva pääsana | A |
| 19 | lesson.md: Matemaattinen heiluri; myös exercises.json L3-05 "$10{,}0\,{}^\circ$ kulmassa"; solutions.md L2-07 "$60\,{}^\circ$ lähtökulmalla"; solutions.md L1-09 "$\pm 4\,\%$ tarkkuudella" | Alle $10^\circ$ heilahduksilla ero on | Alle $10^\circ$:n heilahduksilla ero on | genetiivin pääte puuttuu | A |
| 20 | lesson.md: Esimerkki; myös inquiry.json putoamiskiihtyvyys.hints[1] "Korota ... toiseen" | Korotetaan jaksonajan kaava toiseen ja ratkaistaan $k$: | Korotetaan jaksonajan kaavan molemmat puolet toiseen potenssiin ja ratkaistaan $k$: | puhekielinen lyhennys | A |
| 21 | lesson.md: Yleinen virhekäsitys | Kolmas virhe on sekoittaa jakso puolikkaaseen: yksi jakso on edestakainen liike | Kolmas virhe on pitää puolikasta jaksoa kokonaisena: yksi jakso on edestakainen liike | "sekoittaa puolikkaaseen" epäselvä | A |
| 22 | lesson.md: Vaimeneminen | Siksi kellon paino tai jousi syöttää energiaa vaimenemisen tilalle | Siksi kellon paino tai jousi korvaa energian, jonka vaimeneminen vie | energiaa ei "syötetä tilalle" | A |
| 23 | exercises/exercises.json: fy5-9-L1-05.text | Kuinka pitkän matkan, metreinä, kappale kulkee yhden jakson aikana? | Kuinka pitkän matkan kappale kulkee yhden jakson aikana? Anna vastaus metreinä. | kiilalause, käännösmäinen | A |
| 24 | exercises/exercises.json: fy5-9-L1-06.text | Matemaattisen heilurin pituus ja pienet heilahdukset pidetään samoina, mutta | Matemaattisen heilurin pituus pidetään samana ja heilahdukset pieninä, mutta | heilahduksia ei "pidetä samoina" | A |
| 25 | exercises/exercises.json: fy5-9-L1-06.text | vaihdetaan samankokoiseen, kaksi kertaa raskaampaan kuulaan | vaihdetaan samankokoiseen kuulaan, jonka massa on kaksinkertainen | "n kertaa" + komparatiivi on monitulkintainen | A |
| 26 | exercises/exercises.json: fy5-9-L1-06.choices[1].feedback | kaksi kertaa raskaampaan kuulaan vaikuttaa kaksi kertaa suurempi palauttava voima, mutta kuulaa on myös kaksi kertaa vaikeampi kiihdyttää | kun kuulan massa kaksinkertaistuu, palauttava voima kaksinkertaistuu, mutta samaan kiihtyvyyteen tarvitaankin kaksinkertainen voima | "n kertaa" + komparatiivi on monitulkintainen | A |
| 27 | exercises/exercises.json: fy5-9-L1-07.choices[3].feedback; myös solutions.md L1-07 "jaksonaika pienenee kertoimella $\sqrt{2}$, noin $0{,}71$-kertaiseksi" | jaksonaika pienenee kertoimella $\sqrt{2}$ eli lyhenee mutta ei puolitu. | jaksonaika lyhenee noin $0{,}71$-kertaiseksi ($\tfrac{1}{\sqrt{2}}$) eli ei puolitu. | "pienenee kertoimella" epäselvä, kerroin yli 1 | A |
| 28 | exercises/exercises.json: fy5-9-L1-08.choices[0].text | koska kappale kulkee kaksi kertaa pidemmän matkan | koska kappale kulkee kaksinkertaisen matkan | "n kertaa" + komparatiivi on monitulkintainen | A |
| 29 | exercises/exercises.json: fy5-9-L2-02.text | Jaksonaika halutaan kaksinkertaiseksi samalla jousella lisäämällä punnukseen massaa. | Jaksonaika halutaan kaksinkertaistaa lisäämällä punnukseen massaa. Jousi pysyy samana. | liikaa tietoa peräkkäin | A |
| 30 | exercises/exercises.json: fy5-9-L2-05.text; myös exercises.json L2-06, L2-07, L3-04 ja L3-05 ("Vastaa laatikkoon ...") | Vastaa laatikkoon putoamiskiihtyvyys. | Kirjoita vastauslaatikkoon putoamiskiihtyvyys. | "vastaa" ei saa objektia; luvussa 7 "Kirjoita" | A |
| 31 | exercises/exercises.json: fy5-9-L2-06.text | Opiskelija ripustaa jousesta eri massaisia punnuksia ja mittaa kunkin värähtelyn kymmenen jakson ajan $t_{10}$ (esimerkkiaineisto). | Opiskelija ripustaa jouseen vuorotellen erimassaisia punnuksia ja mittaa jokaisella punnuksella ajan $t_{10}$, joka kuluu kymmeneen jaksoon (esimerkkiaineisto). | väärä sija; "ajan" luetaan väärin | A! |
| 32 | exercises/exercises.json: fy5-9-L2-07.text | heilurin jaksonaikaa eri lähtökulmista $\alpha_0$ | heilurin jaksonaikaa eri lähtökulmilla $\alpha_0$ | väärä sija | A |
| 33 | exercises/solutions.md: fy5-9-L1-04 | Sama arvo vahvistaa, että pienen värähtelyn energia on joulen osia. | Tulos on sama kuin kaavalla. Näin pienen värähtelyn energia on vain osa joulesta. | epälooginen, "joulen osia" | A |
| 34 | exercises/solutions.md: fy5-9-L3-02 | kun matkustajat ovat istuneet ja auto on taas levossa | kun matkustajat ovat istuutuneet ja auto on taas levossa | väärä verbi | A |
| 35 | exercises/solutions.md: fy5-9-L3-02 | Autot keinuvat jousituksellaan noin sekunnin jaksoissa | Auton kori värähtelee jousituksen varassa noin sekunnin jaksonajalla | väärä sija, kömpelö | A |
| 36 | exercises/solutions.md: fy5-9-L1-06 | kun kuula vaihdetaan kaksi kertaa raskaampaan | kun kuula vaihdetaan toiseen, jonka massa on kaksinkertainen | "n kertaa" + komparatiivi on monitulkintainen | A |
| 37 | exercises/solutions.md: fy5-9-L1-06 | Kaksi kertaa raskaampaan kuulaan vaikuttaa kaksi kertaa suurempi palauttava voima, mutta kuulaa on myös kaksi kertaa vaikeampi kiihdyttää | Kun kuulan massa kaksinkertaistuu, palauttava voima kaksinkertaistuu, mutta samaan kiihtyvyyteen tarvitaankin kaksinkertainen voima | "n kertaa" + komparatiivi on monitulkintainen | A |
| 38 | exercises/solutions.md: fy5-9-L1-07 | joten jaksonaika ei muutu samassa suhteessa vaan neliöjuuren verran. | joten jaksonaika ei ole kääntäen verrannollinen jousivakioon vaan sen neliöjuureen. | "neliöjuuren verran" epätarkka | A |
| 39 | exercises/solutions.md: fy5-9-L1-08 | kappale kulkee kaksi kertaa pidemmän matkan, mutta jousen voima on alussa kaksi kertaa suurempi | kappale kulkee kaksinkertaisen matkan, mutta jousen voima on alussa kaksinkertainen | "n kertaa" + komparatiivi on monitulkintainen | A |
| 40 | exercises/solutions.md: fy5-9-L2-05 | Ne asettuvat nousevalle suoralle, jolta pisteitä jää molemmille puolille. | Ne asettuvat nousevan suoran lähelle, ja pisteitä jää suoran molemmille puolille. | "jolta" väärä sija | A |
| 41 | exercises/solutions.md: fy5-9-L2-07; myös solutions.md L3-05 "oppitunnin taulukossa" | Oppitunnin taulukon mukaan | Luvun taulukon mukaan | taulukko on luvussa, ei oppitunnissa | A |
| 42 | exercises/solutions.md: fy5-9-L3-04; myös solutions.md L3-04: "kevyimmästä mittauksesta lasketun", "kevyimmästä mittauksesta laskettu", "Raskaimmasta mittauksesta laskettu" | Kevyimmästä mittauksesta saadaan | Kevyimmän punnuksen mittauksesta saadaan | mittaus ei ole kevyt | A |
| 43 | exercises/solutions.md: fy5-9-L3-05 | malli tekee hieman enemmän työtä, joten nopeus on hieman suurempi | mallissa voima tekee hieman enemmän työtä, joten nopeus on hieman suurempi | malli ei tee työtä | A |
| 44 | kalvot.json: ennuste.notes | Huomio: A:ssa vauhti olisi vakio. | Huomaa: vaihtoehdossa A vauhti olisi vakio. | A on myös ääriasennon merkintä | A |

### fy5-10

| Id | Paikka | Nyt | Ehdotus | Syy | Luokka |
| --- | --- | --- | --- | --- | --- |
| 1 | inquiry.json: ennuste-1.choices[1].text | Se liikkuu ylös ja alas, mutta pysyy samalla kohdalla narun suunnassa. | Se liikkuu ylös ja alas mutta ei siirry narun suunnassa. | kömpelö ilmaus | A |
| 2 | inquiry.json: ennuste-2.prompt | heilutetaan kaksi kertaa tiheämmin, taajuudella $2{,}0\,\text{Hz}$ | heilutetaan kaksinkertaisella taajuudella, $2{,}0\,\text{Hz}$ | "n kertaa" + komparatiivi on monitulkintainen | A |
| 3 | inquiry.json: ennuste-2.choices[0].text | Aalto etenee kaksi kertaa nopeammin, ja | Aalto etenee kaksinkertaisella nopeudella, ja | "n kertaa" + komparatiivi on monitulkintainen | A |
| 4 | inquiry.json: ennuste-2.choices[1].feedback | Kun harjoja syntyy kaksi kertaa tiheämmin ja | Kun harjoja syntyy samassa ajassa kaksi kertaa niin monta ja | "n kertaa" + komparatiivi on monitulkintainen | A |
| 5 | inquiry.json: ennuste-2.choices[1].feedback | ne ovat puolet lähempänä toisiaan. | harjojen väli on puolet entisestä. | "puolet lähempänä" epäselvä | A |
| 6 | inquiry.json: koe-1.intro | anna aallon edetä ainakin kolme sekuntia, niin että se on ohittanut kohdan $P$ ja kulkenut kuvan oikeaan reunaan. | anna aallon edetä ainakin kolme sekuntia, kunnes se on ohittanut kohdan $P$ ja saavuttanut kuvan oikean reunan. | "niin että" epätarkka | A |
| 7 | inquiry.json: koe-1.intro | Kirjaa mittaus. Vaihda sitten aallon lajiksi pitkittäinen, käynnistä uudelleen ja kirjaa taas. | Kirjaa aallon etenemä matka ja kohdan $P$ suurin poikkeama. Vaihda sitten aallon lajiksi pitkittäinen, käynnistä uudelleen ja kirjaa samat lukemat. | ei kerro, mitä kirjataan | A! |
| 8 | inquiry.json: koe-2.intro | Käynnistä aalto, odota, että narussa näkyy ainakin kaksi harjaa, ja kirjaa mittaus ainakin taajuuksilla $1{,}0\,\text{Hz}$ ja $2{,}0\,\text{Hz}$, halutessasi myös $0{,}5\,\text{Hz}$:llä (silloin $\lambda = 4{,}0\,\text{m}$ ja kuvaan mahtuu vain hetkittäin kaksi harjaa, joten aallonpituuden lukema riittää). | Käynnistä aalto ja odota, että narussa näkyy ainakin kaksi harjaa. Kirjaa mittaus ainakin taajuuksilla $1{,}0\,\text{Hz}$ ja $2{,}0\,\text{Hz}$. Halutessasi voit kirjata mittauksen myös taajuudella $0{,}5\,\text{Hz}$. Silloin $\lambda = 4{,}0\,\text{m}$ ja kuvassa näkyy vain hetkittäin kaksi harjaa, joten aallonpituuden lukema riittää. | ylipitkä ohjevirke | A |
| 9 | inquiry.json: koe-3.intro; myös kalvot.json ennuste-kireys.notes "mikä muuttuu, mikä pysyy?" | Mikä muuttuu ja mikä pysyy? | Mikä muuttuu ja mikä pysyy samana? | "pysyy" jää vajaaksi | A |
| 10 | inquiry.json: johtopaatos.criteria[0] | Vastaus vertaa aallon etenemää matkaa kohdan $P$ suurimpaan poikkeamaan ja päättelee, ettei narun aine kulje aallon mukana. | Vertasin aallon etenemää matkaa kohdan $P$ suurimpaan poikkeamaan ja päättelin, ettei narun aine kulje aallon mukana. | vastaus tekijänä | A |
| 11 | inquiry.json: johtopaatos.criteria[1] | Vastaus kertoo, että $P$ liikkui poikittaisessa aallossa kohtisuoraan ja pitkittäisessä aallossa etenemissuunnan suuntaisesti. | Kerroin, että $P$ liikkui poikittaisessa aallossa kohtisuoraan etenemissuuntaa vastaan ja pitkittäisessä aallossa etenemissuunnan suuntaisesti. | vastaus tekijänä; kohtisuoraan mihin? | A |
| 12 | inquiry.json: johtopaatos.criteria[2] | Vastaus laskee tulon $f\lambda$ ja toteaa sen yhtä suureksi kuin $v$ joka rivillä. | Laskin tulon $f\lambda$ joka riviltä ja totesin, että se on yhtä suuri kuin $v$. | vastaus ei laske | A |
| 13 | inquiry.json: johtopaatos.criteria[3] | Vastaus kertoo, että samassa narussa nopeutta muutti narun jännitys eikä taajuus | Kerroin, että samassa narussa nopeutta muutti narun jännitys eikä taajuus | vastaus tekijänä | A |
| 14 | inquiry.json: pohdi.prompt | Vertaa ennusteitasi kokeiden mallin arvoihin. | Vertaa ennusteitasi kokeissa kirjaamiisi arvoihin. | "kokeiden mallin arvoihin" epäselvä | A |
| 15 | inquiry.json: siirto.prompt | Kuinka kauan kestää, että yksi tihentymä kulkee jousen toiseen päähän, $6{,}0\,\text{m}$:n päähän? | Jousen toiseen päähän on matkaa $6{,}0\,\text{m}$. Kuinka kauan yhdeltä tihentymältä kuluu tähän matkaan? | "päähän … päähän" toisto | A |
| 16 | inquiry.json: tarkistus-2.hints[0] | Mikä etäisyys kuvasta on aallonpituus? | Mikä etäisyys kuvassa on aallonpituus? | väärä sija | A |
| 17 | lesson.md: Aalto on etenevä häiriö | eli häiriö etenee narussa kättä kauemmas. | eli häiriö etenee narussa yhä kauemmas kädestä. | "kättä kauemmas" tarkoittaa muuta | A |
| 18 | lesson.md: Aalto on etenevä häiriö | vaikka kohta liikahtaa myöhemmin. | vaikka se lähtee liikkeelle myöhemmin. | epätarkka verbi | A |
| 19 | lesson.md: Esimerkki | tehdäänkö köydessä pulssi vai jaksollinen aalto. | tehdäänkö köyteen pulssi vai jaksollinen aalto. | väärä sija | A |
| 20 | exercises/exercises.json: fy5-10-L1-04.mistakes[0].feedback (2 kohtaa); myös exercises.json L2-01.mistakes[0].feedback | Tarkista, mitä kaava tekee näillä kahdella luvulla. | Tarkista kaavasta, kumpi luku jaetaan kummalla. | kaava ei "tee" luvuilla mitään | B |
| 21 | exercises/exercises.json: fy5-10-L1-07.choices[3].feedback; myös solutions.md L1-07 "joten ne mahtuvat lähemmäs toisiaan" | Harjat mahtuvat siis lähemmäs toisiaan ja aallonpituus lyhenee. | Harjat ovat siis lähempänä toisiaan, ja aallonpituus lyhenee. | "mahtuvat lähemmäs" väärä | A |
| 22 | exercises/exercises.json: fy5-10-L1-09.statements[3].text | kaksi kertaa tiheämpi heilutus kasvattaa | kaksinkertainen heilutustaajuus kasvattaa | "n kertaa" + komparatiivi on monitulkintainen | A |
| 23 | exercises/exercises.json: fy5-10-L1-10.hints[0] | Äänen nopeus löytyy MAFY-taulukon taulukosta *Äänen nopeuksia eri väliaineissa: Kiinteät aineet*. | Äänen nopeus löytyy MAFY-taulukoiden kohdasta *Äänen nopeuksia eri väliaineissa: Kiinteät aineet*. | "taulukon taulukosta" | A |
| 24 | exercises/exercises.json: fy5-10-L2-01.text | Kuvaajassa on kireän narun yhden kohdan poikkeama ajan funktiona | Kuvaaja esittää kireän narun yhden kohdan poikkeamaa ajan funktiona | kuten ke1-7 kohta 20 | A |
| 25 | exercises/exercises.json: fy5-10-L2-03.mistakes[0].feedback | Kun aine vaihtuu, jokin suureista pysyy samana ja jokin muuttuu. Kumpi? | Mikä aallon suureista pysyy samana, kun aine vaihtuu, ja mitkä muuttuvat? | "Kumpi?" ei viittaa mihinkään | B! |
| 26 | exercises/exercises.json: fy5-10-L2-05.text | Anna vastaus suoran kulmakertoimena. | Määritä nopeus suoran kulmakertoimesta. | vastaus on nopeus | A |
| 27 | exercises/exercises.json: fy5-10-L2-07.text | ajan, jonka napsahdus tarvitsee kulkeakseen mikrofonien välin. | ajan, jossa napsahdus kulkee mikrofonien välin. | käännösmäinen | A |
| 28 | exercises/exercises.json: fy5-10-L2-08.text | Kuinka suuri on narun jokaisen kohdan värähtelyn jaksonaika? | Millä jaksonajalla jokainen narun kohta värähtelee? | raskas substantiiviketju | A |
| 29 | exercises/exercises.json: fy5-10-L2-09.text | Arvioi ensin päässä, minkä suuruusluokan aallonpituus on matalimmalla kuultavalla äänellä, jonka taajuus on $20\,\text{Hz}$. | Arvioi ensin päässä, mitä suuruusluokkaa aallonpituus on matalimmalla kuultavalla äänellä, jonka taajuus on $20\,\text{Hz}$. | väärä sija | A |
| 30 | exercises/exercises.json: fy5-10-L2-09.choices[3].feedback | kerrotulla tulolla ei ole aallonpituuden yksikköä. | nopeuden ja taajuuden tulon yksikkö ei ole metri. | "kerrottu tulo", epäselvä | A |
| 31 | exercises/exercises.json: fy5-10-L2-09.reason_prompt | Mikä päättely tuottaa vastauksesi? | Millä päättelyllä sait vastauksesi? | päättely tekijänä | A |
| 32 | exercises/exercises.json: fy5-10-L2-09.reasons[0].feedback | ja matala ääni on pitkä aalto. | ja matalan äänen aallonpituus on suuri. | ääni ei ole pitkä | A |
| 33 | exercises/exercises.json: fy5-10-L3-04.text | Laske pulssin nopeus jokaiselle jännitykselle. Tutki, riippuuko nopeus jännityksestä suoraan verrannollisesti vai jollakin muulla tavalla. | Laske pulssin nopeus jokaisella jännityksellä. Tutki, onko nopeus suoraan verrannollinen jännitykseen vai riippuuko se siitä jollakin muulla tavalla. | väärä sija, kömpelö rakenne | A |
| 34 | exercises/exercises.json: fy5-10-L3-04.text | Anna vastaus aallonpituutena. | Kirjoita vastauslaatikkoon aallonpituus metreinä. | epäselvä ohje | A |
| 35 | exercises/exercises.json: fy5-10-L3-05.text | kahdesta eri paksuisesta osasta | kahdesta eripaksuisesta osasta | yhdyssana | A |
| 36 | exercises/exercises.json: fy5-10-L3-05.text | Kuinka kauan pulssilta kuluu köyden koko matkaan? | Kuinka kauan pulssilta kuluu koko köyden kulkemiseen? | "köyden koko matka" epäluonnollinen | A |
| 37 | exercises/solutions.md: fy5-10-L1-01 | aalto näkyy etenevän silmin seurattavalla vauhdilla. | aallon etenemistä ehtii seurata silmin. | kömpelö | A |
| 38 | exercises/solutions.md: fy5-10-L2-03 | Ääni etenee vedessä noin $\tfrac{1480}{343} \approx 4{,}3$ kertaa nopeammin kuin ilmassa | Äänen nopeus on vedessä noin $\tfrac{1480}{343} \approx 4{,}3$-kertainen ilmaan verrattuna | "n kertaa" + komparatiivi on monitulkintainen | A |
| 39 | exercises/solutions.md: fy5-10-L3-02 | Teräksen ääni on niin nopea, että pituus on vain hieman enemmän kuin ilman ääni kulkisi puolessa sekunnissa ($170\,\text{m}$). | Ääni etenee teräksessä niin nopeasti, että kisko on vain hieman pidempi kuin matka, jonka ääni kulkee ilmassa puolessa sekunnissa ($170\,\text{m}$). | "ilman ääni" luetaan väärin | A! |
| 40 | exercises/solutions.md: fy5-10-L3-03 | vaikka katsojat pysyvät paikoillaan ja vain nousevat ja istuvat. | vaikka katsojat pysyvät paikoillaan ja vain nousevat ja istuutuvat. | väärä verbi | A |
| 41 | exercises/solutions.md: fy5-10-L1-07 | Väite aallonpituuden pysymisestä samana unohtaa, että aallonpituus riippuu nopeuden lisäksi taajuudesta, ja väite aallonpituuden kasvusta on perusyhtälön vastainen. | Aallonpituus ei myöskään pysy samana, koska se riippuu nopeuden lisäksi taajuudesta. Aallonpituuden kasvu olisi perusyhtälön vastaista. | väite ei "unohda", raskas | A |
| 42 | exercises/solutions.md: fy5-10-L1-10 | Taajuus määräytyy lähteestä, joten siitä tulee aallonpituus. | Taajuus määräytyy lähteestä. Aallonpituus saadaan jakamalla nopeus taajuudella. | epälooginen "joten" | A |
| 43 | exercises/solutions.md: fy5-10-L1-10 | Raudassa ääni etenee noin $15$ kertaa nopeammin, joten aallonpituuskin on noin $15$ kertaa pidempi | Raudassa äänen nopeus on noin $15$-kertainen, joten myös aallonpituus on noin $15$-kertainen | "n kertaa" + komparatiivi on monitulkintainen | A |
| 44 | exit-ticket.json: [1].q | heilutetaan kolme kertaa tiheämmin kuin äsken | heilutetaan kolminkertaisella taajuudella äskeiseen verrattuna | "n kertaa" + komparatiivi on monitulkintainen | A |
| 45 | kalvot.json: ennuste.left[0].p | Kättä heilutetaan tasaisesti ylös ja alas. | Narun päätä heilutetaan tasaisesti ylös ja alas. | heilutetaan narua | A |
| 46 | kalvot.json: syntyy.notes | Pysäytä jokaiseen riviin: kuinka pitkälle aalto on edennyt? | Pysähdy jokaisen rivin kohdalla: kuinka pitkälle aalto on edennyt? | väärä sija ja verbi | A |
| 47 | kalvot.json: kello.left[2].p | Narun kohdat vain kävivät paikoillaan ylös ja alas. | Narun kohdat vain liikkuivat paikoillaan ylös ja alas. | "kävivät paikoillaan ylös" outo | A |

### fy5-11

| Id | Paikka | Nyt | Ehdotus | Syy | Luokka |
| --- | --- | --- | --- | --- | --- |
| 1 | inquiry.json: kertaus.choices[0].feedback | Aallonpituutta tarvitaan tänään, kun aallon kokoa verrataan aukon leveyteen. | Aallonpituutta tarvitaan tänään, kun sitä verrataan aukon leveyteen. | "aallon koko" epätarkka termi | A |
| 2 | inquiry.json: koe-1.intro; myös inquiry.json koe-3.intro "Tilanne on aallot ja rako" | Tilanne on aallot ja seinä. | Tilanteena on *aallot ja seinä*. | lukuristiriita, valikon nimi | A |
| 3 | inquiry.json: koe-1.intro | Laita *Näytä alkeisaallot* päälle ja katso, mihin alkeisaaltojen sivuaja osuu. | Laita *Näytä alkeisaallot* päälle ja katso, mihin aallonharjaan alkeisaaltojen yhteinen sivuaja osuu. | epäselvä, mitä katsotaan | A |
| 4 | inquiry.json: siirto.solution | aalto palaa nurkasta tulosuuntaansa vastaan, kuten nurkkaheijastimessa kuuluu. | aalto palaa nurkasta takaisin tulosuuntaansa, kuten nurkkaheijastimessa kuuluukin. | "tulosuuntaansa vastaan" epäselvä | A |
| 5 | inquiry.json: tarkistus-3.model | lähteitä on kuin vain yksi, ja sen alkeisaalto leviää | rako toimii kuin yksi lähde, jonka alkeisaalto leviää | "on kuin vain yksi" kömpelö | A |
| 6 | lesson.md: Aaltorintama ja säde | Suoran rintaman aalto on tasoaalto, ja pistemäisestä lähteestä, | Aalto, jonka rintama on suora, on tasoaalto. Pistemäisestä lähteestä, | outo genetiivi, pitkä virke | A |
| 7 | lesson.md: Huygensin periaate | Kuinka suuren ympyrän säteen alkeisaalto on piirtänyt $2{,}0\,\text{s}$ kuluttua? | Kuinka suuri on ympyränmuotoisen alkeisaallon säde $2{,}0\,\text{s}$:n kuluttua? | aalto ei piirrä sädettä | A! |
| 8 | lesson.md: Diffraktio | koska puheen matalien äänten aallonpituus on noin metrin suuruusluokkaa, oviaukon levyinen. | koska puheen matalien äänten aallonpituus on metrin suuruusluokkaa eli suunnilleen yhtä suuri kuin oviaukon leveys. | aallonpituus ei ole "levyinen" | A |
| 9 | lesson.md: Esimerkki; myös kalvot.json ratk1.left[1] | Kun kumpaakin suoraa käännetään $90^\circ$, niiden välinen kulma ei muutu, | Kun sekä rintamaa että seinää kuvaavaa suoraa käännetään $90^\circ$, niiden välinen kulma ei muutu, | "kumpaakin suoraa" viittaus epäselvä | A |
| 10 | exercises/exercises.json: fy5-11-L1-05.text; myös exercises.json L2-02.text "$3{,}2\,\text{s}$ kuluttua" | kuuluu $1{,}4\,\text{s}$ kuluttua. | kuuluu $1{,}4\,\text{s}$:n kuluttua. | genetiivi puuttuu | A |
| 11 | exercises/exercises.json: fy5-11-L1-08.text | Kuinka kauan pulssin lähettämisestä kuluu, kunnes kaiku palaa? | Kuinka pitkän ajan kuluttua pulssin lähettämisestä kaiku palaa? | "kuluu, kunnes" väärä rakenne | A |
| 12 | exercises/exercises.json: fy5-11-L2-01.text | Kuinka kauan kestää, ennen kuin sama rintama saavuttaa kohdan $B$? | Kuinka paljon myöhemmin rintama koskettaa seinää kohdassa $B$ kuin kohdassa $A$? | ajan alkuhetki epäselvä | A |
| 13 | exercises/exercises.json: fy5-11-L2-03.mistakes[1].feedback | Miten etäisyydet lasketaan yhteen? | Miten seinien välinen etäisyys saadaan niiden etäisyyksistä sinuun? | kysymys ei ohjaa | B |
| 14 | exercises/exercises.json: fy5-11-L2-05.text; myös solutions.md L2-05 "joten jokainen mitattu aika on liian pitkä saman verran" | joten jokainen mitattu aika $t$ on liian pitkä saman verran | joten jokainen mitattu aika $t$ on yhtä paljon liian pitkä | väärä sanajärjestys | A |
| 15 | exercises/exercises.json: fy5-11-L2-05.data.caption | Sovelluksen mittaama kaiun viive eri etäisyyksillä | Sovelluksen mittaama aika eri etäisyyksillä | viive tarkoittaa tehtävässä t0:aa | A |
| 16 | exercises/exercises.json: fy5-11-L2-06.text | Kuinka moninkertainen rako on aallonpituuteen verrattuna siinä mittauksessa, jossa aalto jatkui lähes suorana keilana? | Kuinka monta aallonpituutta leveä rako on siinä mittauksessa, jossa aalto jatkui lähes suorana keilana? | rako ei ole moninkertainen | A |
| 17 | exercises/exercises.json: fy5-11-L2-06.text | Laske myös muiden rakojen suhde $\tfrac{b}{\lambda}$ | Laske suhde $\tfrac{b}{\lambda}$ myös muille raoille | "rakojen suhde" luetaan väärin | A |
| 18 | exercises/exercises.json: fy5-11-L2-07.mistakes[0].feedback | Kulma on kahden säteen välillä. | Mitattu kulma on kahden säteen välinen kulma. | mikä kulma? | B |
| 19 | exercises/exercises.json: fy5-11-L2-08.text | Missä järjestyksessä asetelmat ovat sen mukaan, kuinka voimakkaasti aalto leviää raon takana, heikoimmasta voimakkaimpaan? | Järjestä asetelmat sen mukaan, kuinka voimakkaasti aalto leviää raon takana. Aloita heikoimmasta. | pyyntö vaikealukuinen | A |
| 20 | exercises/exercises.json: fy5-11-L2-09.text; myös exercises.json L2-10.text | Kuvassa on aaltoaltaan pohja ylhäältä katsottuna. | Kuva esittää aaltoallasta ylhäältä katsottuna. | kuvassa aallot, ei pohja | A |
| 21 | exercises/exercises.json: fy5-11-L2-09.mistakes[0].feedback | Laskit ruutuina. | Käytit aallonpituutena ruutujen määrää. | liian lyhyt, epäselvä | A |
| 22 | exercises/exercises.json: fy5-11-L2-10.text | Kuinka monta kertaa raon leveys $b$ on uusi aallonpituus $\lambda$ eli kuinka suuri on suhde $\tfrac{b}{\lambda}$ uudella taajuudella? | Kuinka suuri on raon leveyden $b$ ja uuden aallonpituuden $\lambda$ suhde $\tfrac{b}{\lambda}$? | kysymys kieliopillisesti sekava | A! |
| 23 | exercises/exercises.json: fy5-11-L3-02.mistakes[0].feedback | Tarkista, mistä suunnasta tulokulma mitataan. | Tarkista, mistä suorasta tulokulma mitataan. | mitataan suorasta, ei suunnasta | B |
| 24 | exercises/exercises.json: fy5-11-L3-03.text | Kuinka kauan pulssin lähettämisestä kuluu, kun pulssi saapuu tolpalle toisen kerran? | Kuinka pitkän ajan kuluttua lähettämisestä pulssi saapuu tolpalle toisen kerran? | "kuluu, kun" väärä rakenne | A |
| 25 | exercises/exercises.json: fy5-11-L3-04.text | ja kuinka suuri on pohjan kaltevuuskulma vaakatasoon nähden siinä? | ja kuinka suuri pohjan kaltevuuskulma vaakatasoon nähden siinä on? | "siinä" väärässä paikassa | A |
| 26 | exercises/exercises.json: fy5-11-L3-04.text | Perustele, miksi syvyys saadaan viiveestä puolittamalla, ja miksi | Perustele, miksi äänen kulkema matka pitää puolittaa, kun syvyys lasketaan, ja miksi | viive ei puolitu syvyydeksi | A |
| 27 | exercises/exercises.json: fy5-11-L3-05.text | Kuinka moninkertainen vuoren leveys on FM-radion aallonpituuteen verrattuna? | Kuinka monta FM-radion aallonpituutta vuoren leveys on? | kömpelö kysymys | A |
| 28 | exercises/exercises.json: fy5-11-L3-05.text | ei kulje vuoren ohi. | ei taivu vuoren taakse. | valo kulkee kyllä ohi | B |
| 29 | exercises/solutions.md: fy5-11-L1-02 | Pienellä pinnasta mitatulla kulmalla tulokulma lähestyy $90^\circ$:ta, kuten pitää. | Kun pinnasta mitattu kulma pienenee, tulokulma lähestyy $90^\circ$:ta, kuten pitää. | raskas adessiivi | A |
| 30 | exercises/solutions.md: fy5-11-L1-07 | Taipumisen voimakkuuteen ei vaikuta aallon energia, ja raon leveys yksinään ei ratkaise sitä, vaan se, kuinka leveä rako on aallonpituuteen verrattuna. | Aallon energia ei vaikuta taipumisen voimakkuuteen. Raon leveys yksinäänkään ei ratkaise sitä. Ratkaisevaa on, kuinka leveä rako on aallonpituuteen verrattuna. | sekava "ei … vaan" -rakenne | A |
| 31 | exercises/solutions.md: fy5-11-L1-08 | joten vedessä kaiku palaa $4{,}4$ kertaa nopeammin, koska ääni etenee vedessä $4{,}4$ kertaa nopeammin kuin ilmassa | joten ilmassa kaiun paluu kestäisi $4{,}4$ kertaa niin kauan kuin vedessä, koska äänen nopeus on vedessä $4{,}4$-kertainen ilmaan verrattuna | "n kertaa" + komparatiivi on monitulkintainen | A |
| 32 | exercises/solutions.md: fy5-11-L2-01 | kuten Huygensin rakennelmassa. | kuten Huygensin periaatteen mukaisessa piirroksessa. | "rakennelma" käännösvirhe | A |
| 33 | exercises/solutions.md: fy5-11-L2-01 | Kohtisuorassa tulossa ($\alpha = 0^\circ$) rintama koskettaisi | Jos aalto tulisi kohtisuoraan ($\alpha = 0^\circ$), rintama koskettaisi | epäluonnollinen "tulossa" | A |
| 34 | exercises/solutions.md: fy5-11-L2-03 | Lähempi seinä antaa ensimmäisen kaiun. | Ensimmäinen kaiku tulee lähemmästä seinästä. | seinä ei "anna" kaikua | A |
| 35 | exercises/solutions.md: fy5-11-L2-05 | Sovelluksen mittaama aika on tämän kulkuaika ja tuntematon vakioviive $t_0$. | Sovelluksen mittaama aika on tähän matkaan kuluvan ajan ja tuntemattoman vakioviiveen $t_0$ summa. | epäselvä viittaus, summa puuttuu | A |
| 36 | exercises/solutions.md: fy5-11-L2-06 | jotta se vertautuu rakoihin. | jotta sitä voi verrata rakojen leveyksiin. | "vertautuu" väärä käyttö | A |
| 37 | exercises/solutions.md: fy5-11-L2-06; myös solutions.md L3-05 "kertaa FM-aallonpituuden levyinen" | rako on $8{,}0$ kertaa aallonpituuden levyinen, | rako on $8{,}0$ aallonpituuden levyinen, | "kertaa … levyinen" virheellinen | A |
| 38 | exercises/solutions.md: fy5-11-L3-03 | Tolpalle toisen kerran pulssi on kulkenut köyden pituuden kolme kertaa: | Kun pulssi saapuu tolpalle toisen kerran, se on kulkenut köyden pituuden kolme kertaa: | verbi puuttuu | A |
| 39 | exercises/solutions.md: fy5-11-L3-03 | kuten kahden peräkkäisen merkin vaihdon pitääkin. | kuten kahden peräkkäisen merkinvaihdon jälkeen pitääkin. | virke ei täsmää, yhdyssana | A |
| 40 | exercises/solutions.md: fy5-11-L3-04 | Syvyyden muutokset välillä ovat | Syvyyden muutokset peräkkäisten pisteiden väleillä ovat | mikä väli? | A |
| 41 | exercises/solutions.md: fy5-11-L3-04 | Mittauspisteiden välistä tiedetään vain, että syvyys on päätepisteiden välillä, | Mittauspisteiden välissä syvyyden tiedetään vain olevan päätepisteiden syvyyksien välillä, | syvyys ei ole pisteiden välillä | A |
| 42 | exercises/solutions.md: fy5-11-L2-08 | mutta sen rako on niin leveä, että se taipuu heikoimmin. | mutta sen rako on niin leveä, että aalto taipuu heikoimmin. | "se" viittaa rakoon | A |

### fy5-12

| Id | Paikka | Nyt | Ehdotus | Syy | Luokka |
| --- | --- | --- | --- | --- | --- |
| 1 | inquiry.json: simulaatio.howto | siirrä sitä liu'uilla tai nuolinäppäimillä. | siirrä sitä liukusäätimillä tai nuolinäppäimillä. | termi muualla liukusäädin | B |
| 2 | inquiry.json: koe-1.intro | kirjaa mittaus ainakin kohdissa $x = 0$, | kirjaa matkaero ja amplitudi ainakin kohdissa $x = 0$, | ei kerro, mitä kirjataan | A |
| 3 | inquiry.json: koe-2.intro | kirjaa mittaus ainakin arvoilla | kirjaa suhde $\tfrac{\Delta s}{\lambda}$ ja amplitudi ainakin arvoilla | ei kerro, mitä kirjataan | A |
| 4 | inquiry.json: koe-2.question.choices[1].feedback | $2{,}0\,\text{cm}$ on yksi aallonpituus mutta vain puolikas, kun $\lambda = 4{,}0\,\text{cm}$. | $2{,}0\,\text{cm}$ on kokonainen aallonpituus, kun $\lambda = 2{,}0\,\text{cm}$, mutta vain puolikas, kun $\lambda = 4{,}0\,\text{cm}$. | vertailun toinen ehto puuttuu | A |
| 5 | inquiry.json: johtopaatos.criteria[0] | Nimesin taulukon perusteella, että | Totesin taulukon perusteella, että | väärä verbi | A |
| 6 | inquiry.json: pohdi.prompt | ja miksi peittämällä toisen kaiuttimen ääni voimistuu? | ja miksi ääni voimistuu, kun toinen kaiutin peitetään? | "kaiuttimen ääni" luetaan yhteen | A! |
| 7 | inquiry.json: fourier-kysymys.choices[2].feedback | Taajuuksia ei lasketa keskiarvoksi. | Taajuuksista ei lasketa keskiarvoa. | väärä rektio | A |
| 8 | inquiry.json: tarkistus-1.prompt | Mikä väite pitää paikkansa solmuviivan pisteestä? | Mikä väite solmuviivan pisteestä pitää paikkansa? | väärä sanajärjestys | A |
| 9 | lesson.md: Kaava: Vahvistavan ja heikentävän interferenssin ehto; myös solutions.md L2-09 "erotus pisteestä P"; exit-ticket.json [0].a "erotus tarkastelupisteestä" | **Matkaero** on lähteiden etäisyyksien erotus pisteestä P: | **Matkaero** on niiden matkojen erotus, jotka aallot kulkevat lähteistä pisteeseen P: | "erotus pisteestä P" luetaan väärin | A |
| 10 | lesson.md: Kaava: Vahvistavan ja heikentävän interferenssin ehto; myös solutions.md L1-03 "puolikkaan yli kokonaisen määrän"; solutions.md L3-06 "puolen aallonpituuden verran yli kokonaisen määrän" | Jos matkaero on puolikkaan verran yli kokonaisen määrän aallonpituuksia, harja kohtaa pohjan, | Jos matkaero on puoli aallonpituutta suurempi kuin jokin kokonainen määrä aallonpituuksia, harja kohtaa pohjan, | "puolikkaan verran yli" epäselvä | A |
| 11 | lesson.md: Kuvion viivat | yksi viiva keskinormaalin kummallakin puolella; $n = 0$ on vahvistavassa tapauksessa keskinormaali itse ja heikentävässä kaksi keskinormaalia lähintä solmuviivaa. | yksi viiva keskinormaalin kummallakin puolella. Luku $n = 0$ vastaa vahvistavassa tapauksessa keskinormaalia itseään ja heikentävässä tapauksessa kahta keskinormaalia lähintä solmuviivaa. | luku ei ole viiva, pitkä virke | A |
| 12 | lesson.md: Yleinen virhekäsitys | kulkenut "pidemmän matkan". | kulkenut ”pidemmän matkan”. | suorat lainausmerkit | A |
| 13 | exercises/exercises.json: fy5-12-L1-06.text | Mikä seuraavista kuvaa pulssien tilannetta kohtaamisen jälkeen oikein? | Mikä väite kertoo oikein, mitä pulsseille tapahtuu kohtaamisen jälkeen? | kömpelö kysymys | A |
| 14 | exercises/exercises.json: fy5-12-L1-06.choices[0].text | koska ne kohtaavat vastakkaisin suunnin ja törmäävät | koska ne tulevat vastakkaisista suunnista ja törmäävät | "vastakkaisin suunnin" outo | A |
| 15 | exercises/exercises.json: fy5-12-L2-01.text | on kohtisuorassa kaiuttimien väliseen suoraan nähden. | on kohtisuorassa kaiuttimien välistä suoraa vastaan. | väärä rektio | A |
| 16 | exercises/exercises.json: fy5-12-L2-02.text | ja se on $9{,}0\,\text{cm}$:n päässä lähteestä $S_2$, joka on sitä lähempänä. | ja se on lähempänä lähdettä $S_2$ kuin lähdettä $S_1$. Pisteen Q etäisyys lähteestä $S_2$ on $9{,}0\,\text{cm}$. | "sitä lähempänä" epäselvä | A |
| 17 | exercises/exercises.json: fy5-12-L2-02.mistakes[0].feedback | Tarkista, mihin suuntaan matkaero menee. | Tarkista, kumpi etäisyyksistä on suurempi. | matkaero ei "mene" | B |
| 18 | exercises/exercises.json: fy5-12-L2-04.mistakes[0].feedback | Kuinka pitkän matkan kumpikin ehtii? | Kuinka pitkän matkan kumpikin kulkee ennen kohtaamista? | vajaa kysymys | B |
| 19 | exercises/exercises.json: fy5-12-L2-06.answer (2 kohtaa); myös exercises.json L2-06.answer | Energia jakautuu uudelleen, koska solmuviivoille siirtyy vähemmän ja muualle enemmän. | Energia jakautuu uudelleen: solmuviivoille sitä siirtyy vähemmän ja muualle enemmän. | "koska" ei ilmaise syytä | A |
| 20 | exercises/exercises.json: fy5-12-L2-07.text | pisteissä, joiden matkaero lähteistä on eri suuri | pisteissä, joissa matkaero on eri suuri | "matkaero lähteistä" väärä | A |
| 21 | exercises/exercises.json: fy5-12-L2-07.text; myös exercises.json L3-04.text "b)-kohdan"; exercises.json L3-05.text "a)-kohdan" | Anna b)-kohdan tulos millimetreinä. | Anna b-kohdan tulos millimetreinä. | oikeinkirjoitus: b-kohdan | A |
| 22 | exercises/exercises.json: fy5-12-L2-08.choices[0].feedback; myös exercises.json L2-08.choices[1].feedback; exercises.json L2-08.choices[2].feedback | Jos rivin luulee virheelliseksi, ajattelee, että aallonpituus | Jos luulit riviä virheelliseksi, ajattelit ehkä, että aallonpituus | epäluonnollinen nollapersoona | A |
| 23 | exercises/exercises.json: fy5-12-L2-09.mistakes[0].feedback | Laskit ruutuina. | Laskit matkaeron ruutuina, et metreinä. | liian lyhyt, epäselvä | A |
| 24 | exercises/exercises.json: fy5-12-L2-10.text | c) Kahden samanvaiheisen äänilähteen aallonpituus on $0{,}80\,\text{m}$. | c) Kaksi samanvaiheista äänilähdettä lähettää ääntä, jonka aallonpituus on $0{,}80\,\text{m}$. | lähteellä ei ole aallonpituutta | A |
| 25 | exercises/exercises.json: fy5-12-L2-10.text | Vastaa laatikkoon kohdan c) pienin positiivinen matkaero, jolla interferenssi on heikentävä, metreinä. | Kirjoita vastauslaatikkoon c-kohdan pienin positiivinen matkaero, jolla interferenssi on heikentävä. Anna se metreinä. | "vastaa laatikkoon" kömpelö | A |
| 26 | exercises/exercises.json: fy5-12-L3-04.text | Kaiutin N sijoitetaan kuulijasta kauemmas kuin M, niin että kuulijan kohdalla on hiljaista mahdollisimman pienellä etäisyydellä. | Kaiutin N sijoitetaan kauemmas kuulijasta kuin M. Paikaksi valitaan lähin sellainen kohta, että kuulijan kohdalla on hiljaista. | "hiljaista … etäisyydellä" luetaan väärin | A! |
| 27 | exercises/exercises.json: fy5-12-L3-04.text | jolla kuulijan kohdalla on hiljaisen sijaan voimakas ääni? | jolla kuulijan kohdalla kuuluu voimakas ääni? | kömpelö "hiljaisen sijaan" | A |
| 28 | exercises/exercises.json: fy5-12-L3-05.text | Kuulija kävelee suoraa viivaa, joka on | Kuulija kävelee pitkin suoraa viivaa, joka on | "pitkin" puuttuu | A |
| 29 | exercises/solutions.md: fy5-12-L1-01 | joten tuloksen pitää olla suurempi kuin kumpikaan yksin, $2{,}5\,\text{cm}$, ja $4{,}0\,\text{cm}$ on. | joten tuloksen pitää olla suurempi kuin suuremman pulssin poikkeama $2{,}5\,\text{cm}$, kuten $4{,}0\,\text{cm}$ onkin. | sekava lauserakenne | A |
| 30 | exercises/solutions.md: fy5-12-L1-05 | Viivalla $n = 0$ matkaero on $0$ ja viivalla $n = 1$ $1{,}5\,\text{cm}$; | Viivalla $n = 0$ matkaero on $0$, ja viivalla $n = 1$ se on $1{,}5\,\text{cm}$; | peräkkäiset luvut sekoittuvat | A |
| 31 | exercises/solutions.md: fy5-12-L2-05 | joten ensimmäisen ja kuudennen kohdan välillä on viisi väliä, joten $\Delta x | joten ensimmäisen ja kuudennen kohdan välillä on viisi väliä. Siksi $\Delta x | kaksi "joten" peräkkäin | A |
| 32 | exercises/solutions.md: fy5-12-L3-04 | ja pienin etäisyys pienimmällä luvulla $n = 0$. | ja pienin etäisyys saadaan pienimmällä luvulla $n = 0$. | verbi puuttuu | A |
| 33 | exercises/solutions.md: fy5-12-L3-04 | Taajuudella $340\,\text{Hz}$ ääni on voimakas, ja siis järjestely vaimentaa vain tiettyjä taajuuksia ja tietyssä kohdassa, kun taas melu sisältää monia taajuuksia ja kuulija liikkuu. | Taajuudella $340\,\text{Hz}$ ääni on voimakas. Järjestely vaimentaa siis vain tiettyjä taajuuksia ja vain tietyssä kohdassa, mutta melussa on monia taajuuksia ja kuulija liikkuu. | "ja siis" kömpelö, pitkä virke | A |
| 34 | exercises/solutions.md: fy5-12-L3-04 | ja vaiheero on puoli jaksoa | ja vaihe-ero on puoli jaksoa | yhdysmerkki puuttuu | A |
| 35 | exercises/solutions.md: fy5-12-L3-04 | väliin jäävä suhde kasvaa tasaisesti puolesta ykköseen. | näiden taajuuksien välillä suhde kasvaa tasaisesti puolesta ykköseen. | "väliin jäävä suhde" epäselvä | A |
| 36 | exercises/solutions.md: fy5-12-L3-05 | jos kohta $y_1$ olisi ollut $n = 1$, suhde | jos kohta $y_1$ olisi vastannut lukua $n = 1$, suhde | kohta ei ole luku | A |
| 37 | kalvot.json: otsikko.notes | Kysy: oletteko kuulleet paikkaa, jossa ääni melkein katoaa? | Kysy: oletteko olleet paikassa, jossa ääni melkein katoaa? | paikkaa ei kuulla | A |

### fy5-13

| Id | Paikka | Nyt | Ehdotus | Syy | Luokka |
| --- | --- | --- | --- | --- | --- |
| 1 | inquiry.json: hook.text | Kun heilutustahti osuu sopivaksi, | Kun heilutustahti on sopiva, | epäluonnollinen verbirakenne | A |
| 2 | inquiry.json: kertaus.choices[3].text | Kaksi kertaa suurempi pulssi, koska | Kaksi kertaa niin suuri pulssi, koska | "n kertaa" + komparatiivi on monitulkintainen | A |
| 3 | inquiry.json: ennuste-2.choices[0].text | $200\,\text{Hz}$, kuten kielellä kaksinkertainen. | $200\,\text{Hz}$, joka on kaksinkertainen kuten kielellä. | kömpelö sanajärjestys | A |
| 4 | inquiry.json: ennuste-2.choices[2].feedback | Ominaistaajuudet ovat perustaajuuden kokonaislukukertoja, koska putkeen on mahduttava pariton määrä aallonpituuden neljänneksiä, joten ominaistaajuudet ovat perustaajuuden parittomia kertoja. | Putkeen on mahduttava pariton määrä aallonpituuden neljänneksiä, joten ominaistaajuudet ovat perustaajuuden parittomia kokonaislukukertoja. | kehäperustelu, toisto | A |
| 5 | inquiry.json: simulaatio.model | todellisissa soittimissa suhde riippuu materiaaleista. | todellisissa soittimissa materiaalit vaikuttavat siihen, kuinka moninkertaiseksi poikkeama kasvaa. | epäselvä viittaus: mikä suhde | A |
| 6 | inquiry.json: koe-1.intro | Laske solmut myös kuvasta. | Laske kuvasta myös solmujen lukumäärä. | myös-sana väärässä paikassa | A |
| 7 | inquiry.json: koe-2.intro | Missä putken päässä on solmu, missä kupu huippuja tarkasteltaessa? | Kummassa putken päässä on solmu ja kummassa kupu, kun poikkeama on huipussaan? | kysymys kömpelö ja epäselvä | A! |
| 8 | inquiry.json: tarkistus-2.solution | Putkessa on solmu suljetussa päässä ja toinen solmu $\tfrac{\lambda}{2} = 0{,}40\,\text{m}$ päässä siitä, ja solmusta $\tfrac{\lambda}{4} = 0{,}20\,\text{m}$ eteenpäin kupu avoimessa päässä: $0{,}40\,\text{m} + 0{,}20\,\text{m} = 0{,}60\,\text{m}$, putken pituus. | Suljetussa päässä on solmu, ja toinen solmu on siitä etäisyydellä $\tfrac{\lambda}{2} = 0{,}40\,\text{m}$. Tästä solmusta on $\tfrac{\lambda}{4} = 0{,}20\,\text{m}$ avoimen pään kupuun. Yhteensä matka on $0{,}40\,\text{m} + 0{,}20\,\text{m} = 0{,}60\,\text{m}$, joka on putken pituus. | ylipitkä ja vaikeaselkoinen virke | A |
| 9 | inquiry.json: tarkistus-2.solution | $4L = 2{,}4\,\text{m}$, kolme kertaa pidempi | $4L = 2{,}4\,\text{m}$ eli kolminkertainen | "n kertaa" + komparatiivi on monitulkintainen | A |
| 10 | lesson.md: Seisova aalto: solmut, kuvut ja ominaistaajuudet | kieli on suurimmillaan kapon ja tallan puolivälissä ja pysyy paikallaan kummassakin päässä, ja sen liikealue näkyy vaaleansinisenä. | kielen poikkeama on suurimmillaan kapon ja tallan puolivälissä, ja kielen päät pysyvät paikallaan. Kielen liikealue näkyy vaaleansinisenä. | kieli ei ole suurimmillaan | A |
| 11 | exercises/exercises.json: fy5-13-L1-07.choices[0].feedback | Suljetussa putkessa on solmu ja kupu päissään, | Suljetun putken toisessa päässä on solmu ja toisessa kupu, | kömpelö omistusrakenne | A |
| 12 | exercises/exercises.json: fy5-13-L1-07.choices[2].text | koska suljetun putken ominaistaajuudet ovat perustaajuuden neljän monikertoja. | koska suljetun putken ominaistaajuudet saadaan kertomalla perustaajuus neljän monikerroilla. | virheellinen genetiiviketju | A |
| 13 | exercises/exercises.json: fy5-13-L1-07.choices[2].feedback | mutta kerroin $n$ on pariton, koska ominaistaajuudet ovat $f_n = n f_1$. Luku $600\,\text{Hz} = 4 f_1$ ei ole sellainen. | mutta ominaistaajuuksissa $f_n = n f_1$ kerroin $n$ on aina pariton. Taajuudessa $600\,\text{Hz} = 4 f_1$ kerroin on parillinen. | väärä koska-lause, epäselvä viittaus | A |
| 14 | exercises/exercises.json: fy5-13-L2-06.data.caption | Resonanssit äänirauta $512\,\text{Hz}$ | Resonanssit, kun ääniraudan taajuus on $512\,\text{Hz}$ | sanat ilman taivutusta | A |
| 15 | exercises/exercises.json: fy5-13-L2-08.text | Miten toisen pillin perustaajuus muuttuu ensimmäisen pillin perustaajuuteen verrattuna? | Miten perustaajuus muuttuu, kun ensimmäinen pilli vaihdetaan toiseen? | muuttuu ja verrattuna sekoittuvat | A |
| 16 | exercises/exercises.json: fy5-13-L2-08.choices[2].feedback | saman pituisen pillin | samanpituisen pillin | yhdyssanavirhe | A |
| 17 | exercises/exercises.json: fy5-13-L2-09.text | Täryttäjän taajuus on nyt sellainen, että naru värähtelee kuvan neljän silmukan kuviona. | Täryttäjän taajuus on nyt sellainen, että narussa on neljä silmukkaa kuten kuvassa. | raskas substantiiviketju | A |
| 18 | exercises/exercises.json: fy5-13-L3-05.text | kahta samanpituista, $0{,}800\,\text{m}$:n pituista putkea A ja B. | putkia A ja B, jotka kumpikin ovat $0{,}800\,\text{m}$ pitkiä. | pituinen toistuu | A |
| 19 | exercises/solutions.md: fy5-13-L1-03 | Yhtä pitkä avoin pilli soisi kaksi kertaa korkeammalta, $65{,}4\,\text{Hz}$ | Yhtä pitkä avoin pilli soisi kaksinkertaisella taajuudella, $65{,}4\,\text{Hz}$ | "n kertaa" + komparatiivi on monitulkintainen | A |
| 20 | exercises/solutions.md: fy5-13-L1-03 | sulkemalla pillin yläpään saadaan | sulkemalla pillin yläpää saadaan | väärä objektin sija | A |
| 21 | exercises/solutions.md: fy5-13-L1-04 | yksi kupu, joka on $\tfrac{\lambda}{4} = 0{,}175\,\text{m}$ päässä kummastakin solmusta. | yksi kupu, jonka etäisyys kummastakin solmusta on $\tfrac{\lambda}{4} = 0{,}175\,\text{m}$. | genetiivi puuttuu: m:n päässä | A |
| 22 | exercises/solutions.md: fy5-13-L2-02 | hieman todellista neljännestä lyhyemmän, | hieman lyhyemmän kuin neljännes aallonpituudesta, | epäselvä: minkä neljännes | A |
| 23 | exercises/solutions.md: fy5-13-L2-08 | Puoleen pieneneminen ottaa huomioon vain tulpan, ja nelinkertaistuminen lukee tulpan vaikutuksen väärin päin. | Jos perustaajuus näyttää pienenevän puoleen, on otettu huomioon vain tulppa. Jos se näyttää nelinkertaistuvan, tulpan vaikutus on ymmärretty väärin päin. | vastaus tekijänä | A |
| 24 | exercises/solutions.md: fy5-13-L2-07 | Väite aallonpituuden pysymisestä samana on väärä, | Väite, että aallonpituus pysyisi samana, on väärä, | raskas substantiivirakenne | A |
| 25 | exercises/solutions.md: fy5-13-L3-04 | kumpi suhde $\tfrac{f_1}{F}$ vai $\tfrac{f_1^2}{F}$ on vakio | kumpi suhteista on vakio, $\tfrac{f_1}{F}$ vai $\tfrac{f_1^2}{F}$ | sanajärjestys, pilkut puuttuvat | A |
| 26 | exercises/solutions.md: fy5-13-L3-04 | Mitatut taajuudet $81{,}0\,\text{Hz}$ ja $163{,}0\,\text{Hz}$ vastaavat nelinkertaista voimaa $20{,}0\,\text{N}$ ja $80{,}0\,\text{N}$, ja taajuus on kaksinkertainen: $163{,}0 : 81{,}0 = 2{,}01$, mikä tukee kohtaa b). Ennuste on interpolaation sijaan ekstrapolointia: | Kun voima nelinkertaistuu $20{,}0\,\text{N}$:sta $80{,}0\,\text{N}$:iin, mitattu taajuus kasvaa $81{,}0\,\text{Hz}$:stä $163{,}0\,\text{Hz}$:iin eli noin kaksinkertaiseksi: $163{,}0 : 81{,}0 = 2{,}01$. Tämä tukee kohtaa b). Ennuste on ekstrapolointia eikä interpolointia: | epälooginen ja kömpelö virke | A |
| 27 | exercises/solutions.md: fy5-13-L1-09 | Sävel nousee lähes kolminkertaiseksi eli noin puolitoista oktaavia, mutta ihmisen ääntä se ei muuta samalla tavalla: | Perustaajuus kasvaa lähes kolminkertaiseksi eli sävel nousee noin puolitoista oktaavia, mutta ihmisen ääntä helium ei muuta samalla tavalla: | sävel ei kolminkertaistu; se epäselvä | A |
| 28 | kalvot.json: ratk2.left[3].h | Seuraava ominaistaajuus on pariton kerta | Seuraava ominaistaajuus on perustaajuuden pariton monikerta | kerta väärässä merkityksessä | A |

### fy5-14

| Id | Paikka | Nyt | Ehdotus | Syy | Luokka |
| --- | --- | --- | --- | --- | --- |
| 1 | inquiry.json: ennuste-1.prompt | Nyt tilanne on toinen kuin alun kadunvarressa: seisot itse tien linjalla, kuten simulaation kuulija A, et tien sivussa. | Nyt tilanne on toinen kuin alussa kadun varressa: et seiso tien sivussa vaan suoraan auton ajolinjalla, kuten simulaation kuulija A. | kömpelö rinnastus, tien linjalla | A |
| 2 | inquiry.json: koe-1.intro | (jokainen on pakollinen rivi, koska ennusteiden palaute käyttää niitä) | (tarvitset kaikki kolme riviä, kun luet ennusteiden palautteen) | palaute tekijänä, kömpelö | A |
| 3 | inquiry.json: koe-2.intro | kuin kokeessa 1 (jokainen on pakollinen rivi). | kuin kokeessa 1. Tarvitset kaikki kolme riviä. | kömpelö ohje | A |
| 4 | inquiry.json: fft.prompt | Jos sinulla ei ole mikrofonia, käytä tätä keksittyä esimerkkiaineistoa: $440\,\text{Hz}$:n äänirauta, yksi piikki $440\,\text{Hz}$; sama sävel laulettuna, piikit $440$, $880$, $1320$ ja $1760\,\text{Hz}$, joiden voimakkuudet ovat suhteessa $1{,}0 : 0{,}6 : 0{,}4 : 0{,}2$. Muuten mittaa ainakin kaksi ääntä, esimerkiksi äänirauta ja oma äänesi samalla sävelellä. Kirjaa kummastakin | Mittaa ainakin kaksi ääntä, esimerkiksi ääniraudan ääni ja oma äänesi samalla sävelellä. Jos sinulla ei ole mikrofonia, käytä tätä keksittyä esimerkkiaineistoa: $440\,\text{Hz}$:n ääniraudan spektrissä on yksi piikki $440\,\text{Hz}$:n kohdalla. Samalla sävelellä lauletun äänen spektrissä on piikit $440$, $880$, $1320$ ja $1760\,\text{Hz}$:n kohdalla, ja niiden voimakkuudet ovat suhteessa $1{,}0 : 0{,}6 : 0{,}4 : 0{,}2$. Kirjaa kummastakin äänestä | tehtävä vasta poikkeuksen jälkeen; Muuten epäselvä | A! |
| 5 | inquiry.json: fft.model | Mitatut taajuudet poikkeavat muutaman hertsin: mittausajan $0{,}1\,\text{s}$ spektri erottelee taajuudet vain noin | Mitatut taajuudet voivat poiketa todellisista muutaman hertsin: kun mittausaika on $0{,}1\,\text{s}$, spektri erottelee taajuudet vain noin | poikkeavat mistä; raskas määrite | A |
| 6 | inquiry.json: huojunta-kuvaaja.text | Huojuntataajuus on se, kuinka monta kertaa sekunnissa ääni voimistuu. | Huojuntataajuus kertoo, kuinka monta kertaa sekunnissa ääni voimistuu. | on se, kuinka: kömpelö | A |
| 7 | inquiry.json: huojunta-kuvaaja.question.hints[0] | Voimakas hetki on kohta, jossa täytetty alue on korkeimmillaan. Millä hetkillä niitä on? | Ääni on voimakas, kun täytetty alue on korkeimmillaan. Millä hetkillä näin on? | viittaus: niitä | A |
| 8 | inquiry.json: huojunta-kuvaaja.question.solution | Jos toinen ääniraudoista on $440\,\text{Hz}$, toinen on $f_\text{H} = \|f_1 - f_2\|$ mukaan joko $436\,\text{Hz}$ tai $444\,\text{Hz}$; | Jos toisen ääniraudan taajuus on $440\,\text{Hz}$, toisen taajuus on kaavan $f_\text{H} = \|f_1 - f_2\|$ mukaan joko $436\,\text{Hz}$ tai $444\,\text{Hz}$; | sija puuttuu ennen mukaan-sanaa | A |
| 9 | inquiry.json: pohdi.prompt | Vertaa ennusteitasi kokeiden mallin arvoihin ja Dopplerin kaavoihin. Miten ennusteen 1 tilanne (seisot auton linjalla) eroaa alun kadunvarresta, jossa taajuus liukuu? | Vertaa ennusteitasi kokeissa saamiisi mallin arvoihin ja Dopplerin ilmiön kaavoihin. Miten ennusteen 1 tilanne (seisot auton ajolinjalla) eroaa alun tilanteesta, jossa seisot kadun varressa ja taajuus muuttuu liukuvasti? | genetiiviketju, kömpelö vertailu | A |
| 10 | inquiry.json: tarkistus-2.prompt | Kaiutin lähettää lyhyen naksahduksen, ja mittausohjelman tallentamista signaaleista luetaan, että naksahdus saapuu | Kaiutin lähettää lyhyen naksahduksen. Mittausohjelman tallentamista signaaleista nähdään, että naksahdus saapuu | ylipitkä virke | A |
| 11 | inquiry.json: tarkistus-2.solution | ilmalle, jonka lämpötila on $20\,{}^\circ\text{C}$, eli huoneenlämpöä. | huoneenlämpöiselle ilmalle ($20\,{}^\circ\text{C}$). | irrallinen partitiivi | A |
| 12 | lesson.md: Äänen nopeuden määrittäminen | kuinka kauan ääni kulkee tunnetun matkan. | kuinka kauan äänellä kestää kulkea tunnettu matka. | kuinka kauan + kulkee matkan | A |
| 13 | lesson.md: Äänenkorkeus ja kuuloalue; myös ['kalvot.json ratk1.notes: Lyhyt aallonpituus heijastuu pienistäkin kohteista.'] | lyhyt aallonpituus heijastuu pienistäkin kohteista, kuten hyönteisistä. | lyhytaaltoinen ääni heijastuu pienistäkin kohteista, kuten hyönteisistä. | aallonpituus ei heijastu, ääni heijastuu | A |
| 14 | lesson.md: Huojunta | ja joka kerta aallot palaavat samaan vaiheeseen. | ja jokaisen ylimääräisen värähdyksen kohdalla aallot ovat taas samassa vaiheessa. | epäselvä viittaus: joka kerta | A |
| 15 | lesson.md: Dopplerin ilmiö, kun kuulija liikkuu; myös ['kalvot.json doppler.notes'] | Dopplerin ilmiöllä mitataan nopeuksia: ultraäänilaite mittaa veren virtausnopeutta. | Dopplerin ilmiön avulla mitataan nopeuksia: esimerkiksi ultraäänilaite mittaa veren virtausnopeutta. | ilmiöllä ei mitata; esimerkki irrallaan | A |
| 16 | lesson.md: Esimerkki | eli kieli oli ääniraudan alapuolella: | eli kielen taajuus oli pienempi kuin ääniraudan: | kieli ei ole alapuolella | A |
| 17 | lesson.md: Esimerkki | Jos kieli olisi ollut $443\,\text{Hz}$, | Jos kielen taajuus olisi ollut $443\,\text{Hz}$, | kieli ei ole taajuus | A |
| 18 | exercises/exercises.json: fy5-14-L1-06.text; myös ['solutions.md fy5-14-L1-06 Kysytty: mikä korkeammasta äänestä on pakostakin totta'] | Mikä seuraavista on korkeammasta äänestä pakostakin totta? | Mikä seuraavista pitää varmasti paikkansa korkeammasta äänestä? | puhekielinen, kankea järjestys | A |
| 19 | exercises/exercises.json: fy5-14-L1-07.text | kohti paikallaan seisovaa kuulijaa ja sireeni soi | kohti paikallaan seisovaa kuulijaa, ja sireeni soi | pilkku puuttuu | A |
| 20 | exercises/exercises.json: fy5-14-L1-07.text | Mitä kuulija kuulee sireenin äänenkorkeudelle ambulanssin lähestyessä? | Millaisena kuulija kuulee sireenin äänenkorkeuden ambulanssin lähestyessä? | kieliopiton kysymys | A! |
| 21 | exercises/exercises.json: fy5-14-L1-07.answer (2 kohtaa); myös ['exercises.json fy5-14-L1-07.answer'] | Vakio ja korkeampi kuin sireenin oma, koska aaltorintamat tihenevät edessä. | Samana koko ajan ja korkeampana kuin sireenin oma ääni, koska aaltorintamat tihenevät auton edessä. | vaillinainen: oma mikä, minkä edessä | A |
| 22 | exercises/exercises.json: fy5-14-L1-07.choices[0].text | Yhä korkeampi mitä lähempänä auto on, koska matka kuulijaan lyhenee koko ajan. | Sitä korkeampana, mitä lähempänä auto on, koska matka kuulijaan lyhenee koko ajan. | sitä–mitä-rakenne, sovitus kysymykseen | A |
| 23 | exercises/exercises.json: fy5-14-L1-07.choices[1].text | Täsmälleen sireenin oma taajuus, koska | Täsmälleen sireenin oman taajuuden mukaisena, koska | sovitus korjattuun kysymykseen | A |
| 24 | exercises/exercises.json: fy5-14-L1-07.choices[2].text | Sireenin omaa matalampi, koska | Matalampana kuin sireenin oma ääni, koska | omistaja ilman pääsanaa | A |
| 25 | exercises/exercises.json: fy5-14-L1-09.text; myös ['exercises.json fy5-14-L3-01.text'] | Toisessa tilanteessa kuulija seisoo aivan suoran tien vieressä. | Toisessa tilanteessa kuulija seisoo suoran tien varressa, aivan tien reunassa. | kaksitulkintainen: aivan suoran | A |
| 26 | exercises/exercises.json: fy5-14-L1-11.text | Arvioi ensin päässä, minkä suuruusluokan aallonpituus äänellä on. | Arvioi päässälaskuna, mitä suuruusluokkaa äänen aallonpituus on. | ensin ilman jatkoa, väärä genetiivi | A |
| 27 | exercises/exercises.json: fy5-14-L1-11.choices[1].feedback | etuliite kilo on tulkittu kymmenentuhatta kertaa, | etuliitteen kilo on tulkittu tarkoittavan kymmentätuhatta, | kieliopiton rakenne | A |
| 28 | exercises/exercises.json: fy5-14-L1-11.choices[3].feedback | Tuhat kertaa pidempi aalto kuin kysytty ei mahtuisi huoneeseen | Vastauksesi on tuhatkertainen oikeaan verrattuna. Niin pitkä aalto ei mahtuisi huoneeseen | "n kertaa" + komparatiivi on monitulkintainen | A |
| 29 | exercises/exercises.json: fy5-14-L2-08.choices[0].feedback | mutta puolta ei voi päätellä pelkästä huojunnasta. | mutta pelkästä huojunnasta ei voi päätellä, kumpi taajuus on suurempi. | epäselvä sana: puoli | A |
| 30 | exercises/exercises.json: fy5-14-L3-05.text; myös ['exercises.json fy5-14-L3-05.data.columns[2]: Sillan lähellä', 'solutions.md fy5-14-L3-05: Sillan lähellä; näpäytettäessä'] | Kitaransoittaja näpäyttää $0{,}650\,\text{m}$ pitkää kieltä kahdella tavalla: kielen keskikohdasta ja aivan sillan läheltä. | Kitaransoittaja näppää $0{,}650\,\text{m}$ pitkää kieltä kahdella tavalla: kielen keskeltä ja aivan tallan läheltä. | termi: luvussa 13 talla, ei silta | A |
| 31 | exercises/solutions.md: fy5-14-L2-02 | Ääni kulkee vedessä $\tfrac{1480}{340} \approx 4{,}4$ kertaa nopeammin kuin ilmassa | Äänen nopeus on vedessä $\tfrac{1480}{340} \approx 4{,}4$-kertainen ilmaan verrattuna | "n kertaa" + komparatiivi on monitulkintainen | A |
| 32 | exercises/solutions.md: fy5-14-L3-02 | kieli oli jo valmiiksi viritysääntä korkeammalla. | kielen taajuus oli jo valmiiksi viritysäänen taajuutta suurempi. | kieli ei ole korkeammalla | A |
| 33 | exercises/solutions.md: fy5-14-L1-07 | mitä kuulija kuulee sireenin äänenkorkeudelle auton lähestyessä | millaisena kuulija kuulee sireenin äänenkorkeuden auton lähestyessä | kieliopiton kysymys | A |
| 34 | exercises/solutions.md: fy5-14-L2-06 | Taajuus $262\,\text{Hz}$ on keski-C:n kohdalla, joka sopii molemmille soittimille. | Taajuus $262\,\text{Hz}$ vastaa keski-C:tä, jonka kumpikin soitin pystyy soittamaan. | kömpelö, epäselvä viittaus | A |
| 35 | exercises/solutions.md: fy5-14-L3-05 | eikä solmukohta lähde värähtelemään, joten ne puuttuvat. | eivätkä ne synny, kun kieltä näpätään solmukohdasta. | epäselvä syy-yhteys | A |
| 36 | exercises/solutions.md: fy5-14-L3-05 | kitaran kielelle tavallinen luokka. | mikä on kitaran kielelle tavallinen nopeus. | vaillinainen ilmaus: luokka | A |
| 37 | exercises/solutions.md: fy5-14-L3-05 | amplitudit laskevat noin kuten $\tfrac{1}{n^2}$: | amplitudit pienenevät suunnilleen suhteessa $\tfrac{1}{n^2}$: | käännöksen makuinen | A |
| 38 | exercises/solutions.md: fy5-14-L2-08 | joten puoli päätellään vahasta: se laskee $f_x$:ää. | joten se päätellään vahan vaikutuksesta: vaha pienentää taajuutta $f_x$. | epäselvä sana ja viittaus | A |
| 39 | exercises/solutions.md: fy5-14-L1-11 | riittää, että taajuus ja nopeus ovat oikeaa kymmenpotenssia. | riittää, että taajuuden ja nopeuden kymmenpotenssit ovat oikein. | kömpelö ilmaus | A |
| 40 | exercises/solutions.md: fy5-14-L1-11 | aallonpituus on vielä kymmenesosa tästä. | aallonpituus on vain kymmenesosa tästä. | väärä partikkeli | A |
| 41 | kalvot.json: esim2.left[0].p | soittaa äänimerkkiä $311\,\text{Hz}$. | soittaa äänimerkkiä, jonka taajuus on $311\,\text{Hz}$. | luku irrallaan ilman sijaa | A |

### fy5-15

| Id | Paikka | Nyt | Ehdotus | Syy | Luokka |
| --- | --- | --- | --- | --- | --- |
| 1 | inquiry.json: ennuste-1.title | Ennuste 1: kaksi kertaa kauempana | Ennuste 1: kaksinkertainen etäisyys | "n kertaa" + komparatiivi on monitulkintainen | A |
| 2 | inquiry.json: ennuste-1.choices[0].feedback; myös ['inquiry.json ennuste-1.choices[2].feedback ($4{,}0\\,\\text{m}$:ssä ja $8{,}0\\,\\text{m}$:ssä)'] | Mallissa käy toisin: $4{,}0\,\text{m}$:ssä taso on | Mallissa käy toisin: $4{,}0\,\text{m}$:n päässä taso on | m:ssä ei ole suomea | A |
| 3 | inquiry.json: ennuste-1.choices[0].feedback | intensiteetin muutos kertoimella näkyy tasossa vain muutamana desibelinä. | vaikka intensiteetti muuttuu moninkertaisesti, taso muuttuu vain muutaman desibelin. | käsittämätön: muutos kertoimella | A |
| 4 | inquiry.json: ennuste-2.choices[0].feedback | $180\,\text{dB}$ olisi intensiteetiltään miljardi kertaa yhden kaiuttimen $90\,\text{dB}$ ja tuhansia kertoja suihkukonetta lähietäisyydeltä voimakkaampi. | Tasolla $180\,\text{dB}$ intensiteetti olisi miljardi kertaa niin suuri kuin yhden kaiuttimen tasolla $90\,\text{dB}$ ja tuhansia kertoja niin suuri kuin suihkukoneen lähellä. | ontuva vertailurakenne | A |
| 5 | inquiry.json: pohdi.prompt | Vertaa ennusteitasi kokeiden mallin arvoihin | Vertaa ennusteitasi kokeissa saamiisi mallin arvoihin | genetiiviketju | A |
| 6 | inquiry.json: virhe.choices[3].feedback | noin kolme miljoonaa kertaa kuulokynnys. | noin kolme miljoonaa kertaa niin suuri kuin kuulokynnys. | vertailu vaillinainen | A |
| 7 | inquiry.json: siirto.hints[0] | Kaukaisempi on kaksi kertaa kauempana | Kaukaisempi on kaksi kertaa niin kaukana | "n kertaa" + komparatiivi on monitulkintainen | A |
| 8 | inquiry.json: siirto.mistakes[0].feedback | Kaukaisempi kaiutin on kaksi kertaa kauempana | Kaukaisempi kaiutin on kaksi kertaa niin kaukana | "n kertaa" + komparatiivi on monitulkintainen | A |
| 9 | inquiry.json: tarkistus-1.choices[1].text | eli juuri ja juuri kuultava, kun taajuus | eli ääni on juuri ja juuri kuultavissa, kun taajuus | subjekti puuttuu: ääni | A |
| 10 | inquiry.json: tarkistus-2.prompt; myös ['inquiry.json tarkistus-2.solution Kysytty: paljaana lukuna', 'solutions.md fy5-15-L1-05, L2-05, L3-01 Muunnokset: paljas luku (> luvulla/suhteella ei ole yksikköä)'] | Vastaa paljaana lukuna. | Vastaa pelkkänä lukuna ilman yksikköä. | paljas luku ei suomea | A |
| 11 | inquiry.json: tarkistus-2.mistakes[1].feedback | joten $20\,\text{dB}$ tarkoittaa kertoimen $10 \cdot 10$. | joten $20\,\text{dB}$ tarkoittaa kerrointa $10 \cdot 10$. | väärä sija | A |
| 12 | inquiry.json: tarkistus-2.solution | Kadun ääni ei kuulosta sata kertaa voimakkaammalta vaan noin neljä kertaa niin voimakkaalta | Kadun ääni ei kuulosta satakertaiselta vaan noin nelinkertaiselta | "n kertaa" + komparatiivi on monitulkintainen | A |
| 13 | inquiry.json: tarkistus-3.model | Väite ei pidä. | Väite ei pidä paikkaansa. | vaillinainen sanonta | A |
| 14 | lesson.md: Pistemäinen lähde ja etäisyys | $62\,\text{dB}$ on noin tavallisen keskustelun taso. | $62\,\text{dB}$ vastaa suunnilleen tavallisen keskustelun tasoa. | noin väärässä paikassa | A |
| 15 | lesson.md: Desibeliasteikko | Keskustelu, noin $60\,\text{dB}$, ei siis ole puolet kipukynnyksestä vaan miljoonasosa sen intensiteetistä. | Keskustelun intensiteetti (taso noin $60\,\text{dB}$) ei siis ole puolet kipukynnyksen intensiteetistä vaan miljoonasosa siitä. | keskustelua verrataan intensiteettiin | A |
| 16 | lesson.md: Desibeliasteikko | Joka 20 desibelin välein intensiteetti on sata kertaa suurempi | Aina kun taso kasvaa 20 desibeliä, intensiteetti kasvaa satakertaiseksi | "n kertaa" + komparatiivi on monitulkintainen | A |
| 17 | lesson.md: Intensiteetti tunnetusta tasosta | Esimerkiksi keskustelun $60\,\text{dB}$ antaa $\tfrac{L}{10\,\text{dB}} = 6$, | Esimerkiksi keskustelun tasolla $60\,\text{dB}$ on $\tfrac{L}{10\,\text{dB}} = 6$, | keskustelun 60 dB antaa | A |
| 18 | lesson.md: Esimerkki | ja $4{,}0 \cdot 10^{-3}\,\text{W/m}^2$ on. | ja tulos $4{,}0 \cdot 10^{-3}\,\text{W/m}^2$ on tällä välillä. | lause jää kesken | A |
| 19 | lesson.md: Yleinen virhekäsitys | eivät tuota yhdessä $160\,\text{dB}$, | ei tuota yhdessä $160\,\text{dB}$, | kongruenssi: kaksi konetta ei tuota | A |
| 20 | lesson.md: Yleinen virhekäsitys | intensiteetti on $10^6$ eli miljoona kertaa suurempi | intensiteetti on $10^6$-kertainen eli miljoonakertainen | "n kertaa" + komparatiivi on monitulkintainen | A |
| 21 | exercises/exercises.json: fy5-15-L1-03.text | Moottoripyörän ohittaessa jalankulkijan desibelimittari näyttää | Kun moottoripyörä ohittaa jalankulkijan, desibelimittari näyttää | luetaan: jalankulkijan desibelimittari | A |
| 22 | exercises/exercises.json: fy5-15-L1-07.choices[0].feedback | ja desibelit eivät ole keskiarvoistettavia voimakkuuksia. | eikä yhteistasoa saada desibelien keskiarvona. | raskas johdos | A |
| 23 | exercises/exercises.json: fy5-15-L1-07.choices[1].feedback | Vakiolisäys $3\,\text{dB}$ koskee koko yhteistasoa vain kerran, ei kutakin konetta erikseen. | Yhden koneen tasoon lisätään $3\,\text{dB}$ vain kerran, ei kummastakin koneesta erikseen. | epäselvä: lisäys koskee kerran | A |
| 24 | exercises/exercises.json: fy5-15-L1-07.choices[2].feedback | vasta, kun intensiteetti kasvaa kymmenkertaiseksi, eli kymmenen samanlaisen koneen yhteisvaikutuksesta. | vasta, kun intensiteetti kasvaa kymmenkertaiseksi, eli kun samanlaisia koneita on kymmenen. | raskas substantiivirakenne | A |
| 25 | exercises/exercises.json: fy5-15-L2-06.text | a) Laske, mikä taso olisi $8{,}0\,\text{m}$:n päässä, jos kaiutin olisi pistemäinen lähde eikä ääni heijastuisi, ja $1{,}0\,\text{m}$:n lukema olisi oikea. | a) Oleta, että lukema $1{,}0\,\text{m}$:n päässä on oikea. Laske, mikä taso olisi $8{,}0\,\text{m}$:n päässä, jos kaiutin olisi pistemäinen lähde eikä ääni heijastuisi. | oletus roikkuu virkkeen lopussa | A |
| 26 | exercises/exercises.json: fy5-15-L2-07.text | c) Mikä viittaa siihen, että puhelimen mikrofoni ei toimi enää kohdassa $90{,}0\,\text{dB}$ luotettavasti? | c) Mikä viittaa siihen, että puhelimen mikrofoni ei enää toimi luotettavasti tasolla $90{,}0\,\text{dB}$? | sanajärjestys | A |
| 27 | exercises/exercises.json: fy5-15-L2-08.text | Noin kuinka moninkertainen äänen intensiteetti on kadulla olohuoneeseen verrattuna? | Kuinka moninkertainen äänen intensiteetti kadulla suunnilleen on olohuoneeseen verrattuna? | noin kysymyssanan edessä | A |
| 28 | exercises/exercises.json: fy5-15-L2-10.text | Arvioi ensin päässä, minkä suuruusluokan intensiteetti on kuuntelijan kohdalla. | Arvioi päässälaskuna, mitä suuruusluokkaa intensiteetti on kuuntelijan kohdalla. | ensin ilman jatkoa, väärä genetiivi | A |
| 29 | exercises/exercises.json: fy5-15-L2-10.choices[2].feedback | Pallon ala on $4\pi \approx 12{,}6$ kertaa suurempi | Pallon ala on $4\pi \approx 12{,}6$-kertainen | "n kertaa" + komparatiivi on monitulkintainen | A |
| 30 | exercises/exercises.json: fy5-15-L2-10.reason_prompt | Mikä päättely tuottaa vastauksesi? | Miten päättelit vastauksesi? | käännöksen makuinen | A |
| 31 | exercises/exercises.json: fy5-15-L2-10.reasons[3].feedback | Yksikkö ei ole tarkempi tai epätarkempi vaan sen pitää sopia | Mikään yksikkö ei ole toista tarkempi, vaan yksikön pitää sopia | pilkku puuttuu, kömpelö | A |
| 32 | exercises/exercises.json: fy5-15-L3-02.text | Hyttysen ininä on $0{,}50\,\text{m}$:n päässä hyttysestä tasoltaan $30\,\text{dB}$. | Hyttysen ininän intensiteettitaso $0{,}50\,\text{m}$:n päässä hyttysestä on $30\,\text{dB}$. | ininä on tasoltaan: kömpelö | A |
| 33 | exercises/exercises.json: fy5-15-L3-04.text | Kuinka kaukana kaiuttimesta taso on tämä, kun käytetään kohdan a) tehoa? | Millä etäisyydellä kaiuttimesta taso on tasan $55\,\text{dB}$, kun käytetään kohdan a) tehoa? | epäselvä viittaus: tämä | A |
| 34 | exercises/exercises.json: fy5-15-L3-04.text | ja mikä todellisessa ulkoilmassa voisi saada pitkän matkan tason poikkeamaan mallista. | ja mikä ulkona voisi saada tason poikkeamaan mallista, kun etäisyys on pitkä. | käännöksen makuinen: pitkän matkan taso | A |
| 35 | exercises/solutions.md: fy5-15-L1-02 | se kertoo, kuinka monta kymmenkertaistusta intensiteetti on kuulokynnyksen yläpuolella, kymmenellä kerrottuna. | se saadaan, kun lasketaan, montako kertaa kuulokynnys pitää kymmenkertaistaa, jotta saadaan intensiteetti, ja kerrotaan tämä luku kymmenellä. | vaikeaselkoinen, kerrottuna irrallaan | A |
| 36 | exercises/solutions.md: fy5-15-L2-01 | koska teho ja etäisyys ovat annetut kahdella | koska teho ja etäisyys on annettu kahdella | ovat annetut: ruotsinvoittoinen | A |
| 37 | exercises/solutions.md: fy5-15-L3-02 | $30\,\text{dB}$:n pudotus tarkoittaa tuhannesosaan pienenevää intensiteettiä, ja $\sqrt{1000} \approx 32$-kertainen etäisyys tekee sen. | Kun taso laskee $30\,\text{dB}$, intensiteetti pienenee tuhannesosaan, ja siihen tarvitaan $\sqrt{1000} \approx 32$-kertainen etäisyys. | etäisyys tekijänä | A |
| 38 | exercises/solutions.md: fy5-15-L1-07 | koska kolmen desibelin lisäys koskee koko yhteistasoa vain kerran. | koska yhden koneen tasoon lisätään kolme desibeliä vain kerran. | epäselvä: lisäys koskee kerran | A |
| 39 | exercises/solutions.md: fy5-15-L1-08 | Tämä vastaa yleistä tietoa, että $120\,\text{dB}$ on suihkukoneen läheisyyden tasoa ja sattuu korvaan. | Tulos on uskottava: suihkukoneen lähellä taso on noin $120\,\text{dB}$, ja niin kova ääni sattuu korvaan. | kömpelö: läheisyyden tasoa | A |
| 40 | exercises/solutions.md: fy5-15-L2-05 | Jokainen mittauspiste on edellisen kaksinkertainen, joten etäisyydet ovat | Jokainen etäisyys on kaksi kertaa niin suuri kuin edellinen: etäisyydet ovat | piste ei ole kaksinkertainen; kaksi joten-lausetta | A |
| 41 | exercises/solutions.md: fy5-15-L2-05 | Avoin kenttä toimii siis pistemäisen lähteen mallina. | Pistemäisen lähteen malli sopii siis hyvin avoimella pellolla tehtyihin mittauksiin. | käänteinen: kenttä ei ole malli | A! |
| 42 | exercises/solutions.md: fy5-15-L2-06 | Taso $3{,}96\,\text{dB}$ suurempi tarkoittaa, | Mallia $3{,}96\,\text{dB}$ suurempi taso tarkoittaa, | kieliopiton sanajärjestys | A |
| 43 | exercises/solutions.md: fy5-15-L2-07 | Puhelin ylittää tason keskimäärin $4{,}0\,\text{dB}$ eli arvioi | Puhelin näyttää keskimäärin $4{,}0\,\text{dB}$ liikaa eli arvioi | puhelin ei ylitä tasoa | A |
| 44 | exercises/solutions.md: fy5-15-L2-07 | joten lukema ei seuraa muita; | joten virhe ei ole enää sama kuin pienemmillä tasoilla; | epäselvä: seuraa muita | A |
| 45 | exercises/solutions.md: fy5-15-L2-07 | antaa luvun $2$ ja $3{,}2$ väliltä, ja $2{,}5$ on. | antaa luvun $2$:n ja $3{,}2$:n väliltä, ja $2{,}5$ on tällä välillä. | lause jää kesken, sija puuttuu | A |
| 46 | exercises/solutions.md: fy5-15-L3-04 | Pitkällä matkalla ilmassa tapahtuvan vaimenemisen, maan ja kasvillisuuden vaimennuksen, tuulen ja lämpötilakerrosten sekä rakennusten heijastusten takia todellinen taso voi poiketa mallista, koska malli ei sisällä niitä; todellinen taso voi olla pienempi tai suurempi kuin malli ennustaa (ilman ja maan vaimennus pienentää sitä yleensä, heijastukset suurentavat), joten tulos $3{,}2 \cdot 10^{2}\,\text{m}$ on arvio. | Malli ei ota huomioon ilman, maan ja kasvillisuuden vaimennusta, tuulta, lämpötilakerroksia eikä rakennusten heijastuksia. Siksi todellinen taso voi pitkällä matkalla olla pienempi tai suurempi kuin malli ennustaa: ilman ja maan vaimennus yleensä pienentää sitä, heijastukset suurentavat. Tulos $3{,}2 \cdot 10^{2}\,\text{m}$ on siis arvio. | ylipitkä virke, toisto | A |
| 47 | exercises/solutions.md: fy5-15-L3-05 | ja rumpujen tasosta tasoyhtälöllä sekä etäisyyden kaksinkertaistumisen vaikutuksella. | ja rumpujen intensiteetti tasosta tasoyhtälöllä ja etäisyyden neliön käänteislailla. | subjekti puuttuu, epäselvä vaikutus | A |
| 48 | exercises/solutions.md: fy5-15-L2-09 | joten lähde on pistemäinen ja kuulokynnys $I_0 | joten lähde on pistemäinen; kuulokynnys $I_0 | ja yhdistää väärin | A |
| 49 | exercises/solutions.md: fy5-15-L2-10 | riittää, että teho ja ala ovat oikeaa kymmenpotenssia. | riittää, että tehon ja alan kymmenpotenssit ovat oikein. | kömpelö ilmaus | A |
| 50 | kalvot.json: loppu.left[2].p | tiivistää välin noin lukemiin | tiivistää välin suunnilleen lukemiin | noin väärässä paikassa | A |

### fy5-16

| Id | Paikka | Nyt | Ehdotus | Syy | Luokka |
| --- | --- | --- | --- | --- | --- |
| 1 | inquiry.json: kertaus.choices[0].feedback | vastaisi noin miljardi kertaa suurempaa intensiteettiä | vastaisi noin miljardikertaista intensiteettiä | "n kertaa" + komparatiivi on monitulkintainen | A |
| 2 | inquiry.json: ennuste-1.reveal.pending | Vertaa sitä ennen ennustettasi Tutki-vaiheen taulukkoon. | Vertaa ennustettasi sitä ennen Tutki-vaiheen taulukkoon. | luetaan ensin: vertaa sitä | A |
| 3 | inquiry.json: ennuste-2.choices[2].feedback | eikä matalaa huminaa saada kuntoon ilman paksuja kupuja. | eikä matala humina vaimene kunnolla ilman paksuja kupuja. | saada kuntoon: väärä sanonta | A |
| 4 | inquiry.json: taulukko.text | kertoo, montako kertaa suurempi intensiteetti on kuin tasolla $85\,\text{dB}$ | kertoo, kuinka moninkertainen intensiteetti on tasoon $85\,\text{dB}$ verrattuna | "n kertaa" + komparatiivi on monitulkintainen | A |
| 5 | inquiry.json: mittaus.text | opiskelijat mittasivat puhelimen äänitasosovelluksella tasaista kohinaa soittavan pienen kaiuttimen tasoa eri etäisyyksillä kahdessa paikassa: | opiskelijat mittasivat puhelimen äänitasosovelluksella pienen kaiuttimen äänen tasoa eri etäisyyksillä. Kaiutin soitti tasaista kohinaa. Mittaus tehtiin kahdessa paikassa: | raskas määriteketju | A |
| 6 | inquiry.json: siirto.mistakes[2].feedback | se on vain kaksi kaksinkertaistumista, joten | etäisyys kaksinkertaistuu vain kahdesti, joten | epäselvä: se | A |
| 7 | inquiry.json: siirto.solution | intensiteetti on $16$-kertaisesti pienempi, joten aika on | intensiteetti on vain kuudestoistaosa, joten aika on | 16-kertaisesti pienempi | A |
| 8 | inquiry.json: tarkistus-2.solution | ja jokainen $3\,\text{dB}$ sen yli, mikä vastaa ylempää toiminta-arvoa, puolittaa vertailuajan. | ja jokainen $3\,\text{dB}$ ylemmän toiminta-arvon yli puolittaa vertailuajan. | vaikeaselkoinen sivulause | A |
| 9 | lesson.md: Melu, akustiikka ja äänentoisto | punaiset kuulosuojaimet | punaiset kuulonsuojaimet | termi vaihtelee | A |
| 10 | lesson.md: Annos: taso ja aika | intensiteettitason kasvu $3\,\text{dB}$ vastaa noin intensiteetin kaksinkertaistumista. | kun intensiteettitaso kasvaa $3\,\text{dB}$, intensiteetti suunnilleen kaksinkertaistuu. | noin väärässä paikassa, sija | A |
| 11 | lesson.md: Annos: taso ja aika | sekunnissa kaksi kertaa enemmän energiaa | sekunnissa kaksi kertaa niin paljon energiaa | "n kertaa" + komparatiivi on monitulkintainen | A |
| 12 | lesson.md: Annos: taso ja aika | Siksi melutaso, joka on vain muutaman desibelin suurempi, voi lyhentää moninkertaisesti aikaa, jossa sama annos kertyy. | Siksi aika, jossa sama annos kertyy, voi lyhentyä murto-osaan, vaikka melutaso on vain muutaman desibelin suurempi. | lyhentää moninkertaisesti | A |
| 13 | lesson.md: Kaava: Melualtistuksen vertailuaika | ja etäisyyden kaksinkertaistuminen pistemäisestä lähteestä laskee tasoa avoimessa tilassa noin $6\,\text{dB}$. | ja kun etäisyys pistemäisestä lähteestä kaksinkertaistuu avoimessa tilassa, taso laskee noin $6\,\text{dB}$. | määrite irrallaan pääsanastaan | A |
| 14 | lesson.md: Kaava: Melualtistuksen vertailuaika | Kuulonsuojain vähentää korvaan pääsevää tasoa, hyvin asetettuna, vaimennuksensa verran. | Hyvin asetettu kuulonsuojain pienentää korvaan pääsevää tasoa vaimennuksensa verran. | irrallinen lisäys keskellä | A |
| 15 | lesson.md: Jälkikaiunta | konserttisalissa musiikki hyötyy noin kahden sekunnin ajasta. | kun taas konserttisalissa musiikille sopii noin kahden sekunnin aika. | musiikki hyötyy ajasta | A |
| 16 | lesson.md: Jälkikaiunta | joten sama puhe antaa kaikkialla korkeamman melutason ja tavut sotkeutuvat toisiinsa. | joten sama puhe nostaa melutasoa kaikkialla enemmän ja tavut sotkeutuvat toisiinsa. | puhe antaa tason | A |
| 17 | lesson.md: Tiivistelmä | ei saa ylittää kuulonsuojaimet huomioiden. | ei saa ylittää, kun kuulonsuojainten vaimennus otetaan huomioon. | virkakielinen lauseenvastike | B |
| 18 | exercises/exercises.json: fy5-16-L1-01.text | Kuinka monen tunnin käytössä ilman kuulonsuojaimia hänelle kertyy päivässä sama energia-annos kuin ylempää toiminta-arvoa vastaavassa altistuksessa, $8\,\text{h}$ tasolla $85\,\text{dB}$? | Hän ei käytä kuulonsuojaimia. Kuinka monen tunnin käytön aikana hänelle kertyy sama energia-annos kuin $8\,\text{h}$:n aikana tasolla $85\,\text{dB}$ (ylempi toiminta-arvo)? | kysymys hukkuu määriteketjuun | A! |
| 19 | exercises/exercises.json: fy5-16-L1-07.text | Sisällä, ikkunat kiinni, taso on $41\,\text{dB}$. | Sisällä taso on $41\,\text{dB}$, kun ikkunat ovat kiinni. | irrallinen lisäys | A |
| 20 | exercises/exercises.json: fy5-16-L1-09.text | Kuinka monessa tunnissa ruohonleikkurin käyttäjälle kertyy ilman kuulonsuojaimia sama energia-annos kuin ylempää toiminta-arvoa vastaavassa altistuksessa, $8\,\text{h}$ tasolla $85\,\text{dB}$? | Ruohonleikkurin käyttäjällä ei ole kuulonsuojaimia. Kuinka monessa tunnissa hänelle kertyy sama energia-annos kuin $8\,\text{h}$:ssa tasolla $85\,\text{dB}$ (ylempi toiminta-arvo)? | kysymys hukkuu määriteketjuun | A! |
| 21 | exercises/exercises.json: fy5-16-L2-01.text | Kuinka monessa tunnissa hallissa ilman kuulonsuojaimia olevalle työntekijälle kertyy ylempää toiminta-arvoa vastaava päivän energia-annos ($8\,\text{h}$ tasolla $85\,\text{dB}$), kun molemmat koneet ovat käynnissä? | Työntekijällä ei ole kuulonsuojaimia, ja molemmat koneet ovat käynnissä. Kuinka monessa tunnissa hänelle kertyy ylempää toiminta-arvoa vastaava päivän energia-annos ($8\,\text{h}$ tasolla $85\,\text{dB}$)? | raskas määriteketju kysymyksessä | A! |
| 22 | exercises/exercises.json: fy5-16-L2-01.mistakes[0].feedback | Kaksi konetta on yhdessä yksittäistä voimakkaampi. | Kaksi konetta tuottaa yhdessä voimakkaamman äänen kuin yksi. | kömpelö, kongruenssi | B |
| 23 | exercises/exercises.json: fy5-16-L2-03.mistakes[0].feedback | Intensiteetti pienenee etäisyyden neliössä. | Intensiteetti on kääntäen verrannollinen etäisyyden neliöön. | pienenee neliössä: epätarkka sanonta | B |
| 24 | exercises/exercises.json: fy5-16-L2-05.text | mitattiin puhelimella ennen levyjä ja levyjen jälkeen samoilla ajanhetkillä. | mitattiin puhelimella ennen levyjen asentamista ja sen jälkeen, kummallakin kerralla yhtä pitkän ajan kuluttua taputuksesta. | levyjen jälkeen; ajanhetket epäselvät | A |
| 25 | exercises/exercises.json: fy5-16-L2-08.text; myös ['solutions.md fy5-16-L2-08 Kysytty: minkä päätelmän ... tukevat'] | Minkä päätelmän aineisto tukee? | Mitä päätelmää aineisto tukee? | tukea vaatii partitiivin | A |
| 26 | exercises/exercises.json: fy5-16-L2-08.choices[0].feedback | Taso pienenee joka kaksinkertaistuksella saman määrän desibelejä. | Taso pienenee yhtä monta desibeliä aina, kun etäisyys kaksinkertaistuu. | kömpelö johdos | A |
| 27 | exercises/exercises.json: fy5-16-L2-09.text | Kuinka monessa minuutissa hänelle kertyy sama energia-annos kuin ylempää toiminta-arvoa vastaavassa altistuksessa, $8\,\text{h}$ tasolla $85\,\text{dB}$? | Kuinka monessa minuutissa hänelle kertyy sama energia-annos kuin $8\,\text{h}$:ssa tasolla $85\,\text{dB}$ (ylempi toiminta-arvo)? | raskas määriteketju | A |
| 28 | exercises/exercises.json: fy5-16-L2-10.text | Aineiston taulukossa $85\,\text{dB}$ on ylempi toiminta-arvo. Mitä siitä aineiston mukaan seuraa työpaikalla? | Aineiston taulukossa $85\,\text{dB}$ on ylempi toiminta-arvo. Mitä työpaikalla on aineiston mukaan tehtävä, kun altistus saavuttaa tai ylittää sen? | epäselvä viittaus: siitä | B! |
| 29 | exercises/exercises.json: fy5-16-L3-02.text | Kahden rivitalon pihoilla on kummallakin samanlainen ilmalämpöpumpun ulkoyksikkö, jonka taso on | Kahden rivitalon kummallakin pihalla on samanlainen ilmalämpöpumpun ulkoyksikkö, jonka melutaso on | kömpelö: pihoilla on kummallakin | A |
| 30 | exercises/exercises.json: fy5-16-L3-03.text | Vastamelukuulokkeet vaimentavat lentokoneen moottorin matalan huminan, jonka taajuus on noin $100\,\text{Hz}$, hyvin. | Vastamelukuulokkeet vaimentavat hyvin lentokoneen moottorin matalaa huminaa, jonka taajuus on noin $100\,\text{Hz}$. | hyvin jää irralleen loppuun | A |
| 31 | exercises/exercises.json: fy5-16-L3-05.text | b) Kuinka monessa tunnissa kuulijalle kertyy paikallaan tulppien kanssa ylempää toiminta-arvoa vastaava energia-annos | b) Kuulija pysyy paikallaan ja käyttää tulppia. Kuinka monessa tunnissa hänelle kertyy ylempää toiminta-arvoa vastaava energia-annos | kertyy paikallaan tulppien kanssa | A |
| 32 | exercises/exercises.json: fy5-16-L3-05.text | Kuinka monta prosenttia annos on vertailuannoksesta, ja jääkö annos vertailuannoksen alle, jos kuulija siirtyy etäisyydelle $16\,\text{m}$ ja pitää tulpat siellä edelleen korvissaan? | Kuinka monta prosenttia annos on vertailuannoksesta, jos kuulija pysyy paikallaan ja käyttää tulppia? Jääkö annos vertailuannoksen alle, jos hän onkin koko konsertin ajan etäisyydellä $16\,\text{m}$ tulpat korvissaan? | kaksi eri tilannetta sekoittuu | A! |
| 33 | exercises/solutions.md: fy5-16-L2-01 | kokonaisenergia kertyy kaksi kertaa nopeammin, ja | kokonaisenergia kertyy kaksinkertaisella nopeudella, ja | "n kertaa" + komparatiivi on monitulkintainen | A |
| 34 | exercises/solutions.md: fy5-16-L2-03 | Etäisyydet $2\,\text{m}$, $4\,\text{m}$, $8\,\text{m}$ ja $16\,\text{m}$ antavat tasot | Etäisyyksillä $2\,\text{m}$, $4\,\text{m}$, $8\,\text{m}$ ja $16\,\text{m}$ tasot ovat | etäisyydet tekijänä | A |
| 35 | exercises/solutions.md: fy5-16-L2-04 | $60\,\text{dB}$ vaatii yhtä monta kertaa pidemmän ajan kuin mitattu lasku on pienempi. | mitattu aika kerrotaan luvulla, joka kertoo, kuinka moninkertainen $60\,\text{dB}$:n lasku on mitattuun laskuun verrattuna. | käsittämätön vertailu | A! |
| 36 | exercises/solutions.md: fy5-16-L3-02 | Tulos on hiljaisen keskustelun alapuolella, | Taso on pienempi kuin hiljaisen keskustelun taso, | tulos keskustelun alapuolella | A |
| 37 | exercises/solutions.md: fy5-16-L1-08 | Ääni, joka liikuttaa kalvoa ja synnyttää jännitteen, on mikrofonin toimintaa eikä kaiuttimen. | Mikrofonissa tapahtuu päinvastoin: ääni liikuttaa kalvoa, ja liike synnyttää jännitteen. | ääni ei ole toimintaa | A |
| 38 | exercises/solutions.md: fy5-16-L2-05 | taso laskee $40{,}1\,\text{dB} : 15{,}9\,\text{dB} \approx 2{,}5$ kertaa nopeammin | taso laskee $40{,}1\,\text{dB} : 15{,}9\,\text{dB} \approx 2{,}5$-kertaisella nopeudella | "n kertaa" + komparatiivi on monitulkintainen | A |
| 39 | exercises/solutions.md: fy5-16-L2-06 | Aalto kiertyy esteen ohi sitä paremmin, | Aalto taipuu esteen taakse sitä paremmin, | termi on taipua | A |
| 40 | exercises/solutions.md: fy5-16-L3-04 | joten $5{,}3\,\text{dB}$ täyttyy helposti. | joten vaatimus $5{,}3\,\text{dB}$ täyttyy helposti. | desibeli ei täyty | A |
| 41 | exercises/solutions.md: fy5-16-L3-05 | kaksi merkitsevää numeroa kuten vaimennuksessa ja kestossa. | kaksi merkitsevää numeroa kuten kestossa. | vaimennus 8 dB: yksi numero | B |
| 42 | exercises/solutions.md: fy5-16-L2-09 | tasojen $6\,\text{dB}$ ($120\,\text{min}$) ja $9\,\text{dB}$ ($60\,\text{min}$) välissä, joten noin $76\,\text{min}$ on järkevä. | siis $6\,\text{dB}$:n ($120\,\text{min}$) ja $9\,\text{dB}$:n ($60\,\text{min}$) ylityksen välissä, joten noin $76\,\text{min}$ on järkevä tulos. | ylitys ei ole taso; vajaa | A |
| 43 | exercises/solutions.md: fy5-16-L2-10 | $3\,\text{dB}$:n lisäys noin kaksinkertaistaa intensiteetin | $3\,\text{dB}$:n lisäys suunnilleen kaksinkertaistaa intensiteetin | noin verbin edessä | A |
| 44 | exit-ticket.json: [0].q | Montako kertaa suurempi intensiteetti on | Kuinka moninkertainen intensiteetti on | "n kertaa" + komparatiivi on monitulkintainen | A |
| 45 | kalvot.json: tasolla115.left[0].p | Arvioi ensin: tunti, minuutteja vai sekunteja? | Arvioi ensin: tunteja, minuutteja vai sekunteja? | luku ei ole yhtenäinen | A |

### fy5-17

| Id | Paikka | Nyt | Ehdotus | Syy | Luokka |
| --- | --- | --- | --- | --- | --- |
| 1 | inquiry.json: ennuste-1.choices[0].feedback | joten rajapinta on puolet tästä, noin $5{,}0\,\text{cm}$:n syvyydellä: | joten rajapinnan syvyys on puolet tästä eli noin $5{,}0\,\text{cm}$: | rajapinta ei ole puolet matkasta | A |
| 2 | inquiry.json: rajapinnat.text | kuinka suuri osa ultraäänipulssin energiasta heijastuu kohtisuoraan osuvana eri rajapinnoilta. | kuinka suuri osa ultraäänipulssin energiasta heijastuu eri rajapinnoilta, kun pulssi osuu rajapintaan kohtisuorasti. | osuvana: määrite irrallaan | A |
| 3 | inquiry.json: seismi.question.prompt | Kuinka monta kilometriä etäisyyttä vastaa yksi sekunti aikaeroa? Vastaa yksikössä km/s. | Kuinka monta kilometriä etäisyys kasvaa, kun aikaero kasvaa yhden sekunnin? Anna tulos kilometreinä sekuntia kohti (km/s). | kysymyksen rakenne sekava | A! |
| 4 | inquiry.json: siirto.mistakes[0].feedback | syvyys on oltava metreinä: | syvyyden on oltava metreinä: | nesessiivirakenne vaatii genetiivin | A |
| 5 | inquiry.json: virhe.choices[0].feedback | Tarkistus: P-aalto kulkee sen $28\,\text{s}$:ssa | Tarkistus: P-aalto kulkee tämän matkan $28\,\text{s}$:ssa | epäselvä viittaus: sen | A |
| 6 | inquiry.json: tarkistus-2.solution | Jos olisi unohtanut paluumatkan, silmä olisi ollut lähes $5\,\text{cm}$ pitkä, | Jos paluumatka olisi unohtunut, silmän pituudeksi olisi saatu lähes $5\,\text{cm}$, | subjekti puuttuu, silmä ei muutu | A |
| 7 | inquiry.json: tarkistus-3.criteria[0] | Vastaus kertoo, että suurempi taajuus | Kerron, että suurempi taajuus | vastaus tekijänä; muissa luvuissa "Kerroin" | A |
| 8 | inquiry.json: tarkistus-3.criteria[1] | Vastaus kertoo, että vaimeneminen | Kerron, että vaimeneminen | vastaus tekijänä; muissa luvuissa "Kerroin" | A |
| 9 | inquiry.json: tarkistus-3.criteria[2] | Vastaus kytkee valinnat kohteiden syvyyteen: | Kytken valinnat kohteiden syvyyteen: | vastaus tekijänä; muissa luvuissa "Kerroin" | A |
| 10 | inquiry.json: tarkistus-3.criteria[3] | Vastaus toteaa, että valinta | Totean, että valinta | vastaus tekijänä; muissa luvuissa "Kerroin" | A |
| 11 | lesson.md: Kaiku kertoo syvyyden; myös ['inquiry.json ennuste-1.choices[1].feedback', 'solutions.md fy5-17-L1-01, L1-03, L1-04 Periaate'] | kaiun kulkuaikana se etenee kaksi kertaa rajapinnan syvyyden. | se etenee kaiun kulkuaikana matkan, joka on kaksi kertaa rajapinnan syvyys. | etenee kaksi kertaa syvyyden | A |
| 12 | lesson.md: Kaiku kertoo syvyyden | Rajapinta on puolet tästä eli noin $2{,}0\,\text{cm}$:n syvyydellä. | Rajapinnan syvyys on puolet tästä eli noin $2{,}0\,\text{cm}$. | rajapinta ei ole puolet matkasta | A |
| 13 | lesson.md: Miksi geeliä tarvitaan | joten luun taakse jää kaikuja antamaton varjo. | joten luun taakse jää varjo, josta ei palaa kaikuja. | kankea partisiippi | A |
| 14 | lesson.md: Miksi geeliä tarvitaan; myös ['kalvot.json geeli.notes'] | Prosenttiluvut ovat tyypillisiä mallin arvoja kohtisuoralle tulolle: | Prosenttiluvut ovat tyypillisiä mallin arvoja, kun aalto osuu rajapintaan kohtisuorasti: | ammattikieltä: kohtisuora tulo | A |
| 15 | lesson.md: Kaikuluotaus luonnossa ja tekniikassa (lisätieto); myös ['solutions.md fy5-17-L1-05 Järkevyys: etenee noin 198 m/s'] | ääni etenee vedessä noin $1400\text{–}1500\,\text{m/s}$ lämpötilasta riippuen. | äänen nopeus vedessä on lämpötilasta riippuen noin $1400\text{–}1500\,\text{m/s}$. | nopeus-sana puuttuu | A |
| 16 | lesson.md: Maanjäristysaallot | Kun järistyksiä havaittiin eri puolilla maapalloa, huomattiin, ettei S-aaltoja havaita järistystä vastapäätä olevalla puoliskolla, kun kulmaetäisyys järistyksestä eli Maan keskipisteestä mitattu kulma on yli noin $103^\circ$. | Eri puolilla maapalloa tehdyissä mittauksissa huomattiin, että S-aaltoja ei havaita järistystä vastapäätä olevalla alueella. Alue alkaa siitä, missä kulmaetäisyys järistyksestä eli Maan keskipisteestä mitattu kulma on noin $103^\circ$. | kolme sisäkkäistä kun/että-lausetta | A |
| 17 | lesson.md: Kaava: Etäisyys aallon kulkuajasta | kun nopeus on ilman tai veden äänen nopeus. | kun nopeutena käytetään äänen nopeutta ilmassa tai vedessä. | veden äänen nopeus | A |
| 18 | exercises/exercises.json: fy5-17-L1-06.text | Maanjäristyksen jälkeen asemat järistystä vastapäätä maapallon toisella puolella havaitsevat P-aallon mutta eivät S-aaltoa. | Maanjäristyksen jälkeen maapallon toisella puolella olevat asemat havaitsevat P-aallon mutta eivät S-aaltoa. | kaksi irrallista paikanmääritettä | A |
| 19 | exercises/exercises.json: fy5-17-L1-08.answer (2 kohtaa); myös ['exercises.json fy5-17-L1-08.choices[3].text (sama teksti)', 'solutions.md fy5-17-L1-08 Mallivastaus', 'lesson.md Tiivistelmä: Suuri taajuus ... vaimenee nopeasti'] | Suuri taajuus vaimenee kudoksessa nopeasti, joten syvältä tulevat kaiut olisivat liian heikkoja. | Suuritaajuinen ultraääni vaimenee kudoksessa nopeasti, joten syvältä tulevat kaiut olisivat liian heikkoja. | ääni vaimenee, ei taajuus | A |
| 20 | exercises/exercises.json: fy5-17-L2-03.text | Mikä on suurin pulssien lähetystaajuus? | Millä taajuudella laite voi enintään lähettää pulsseja? | sekoittuu ultraäänen taajuuteen | A |
| 21 | exercises/exercises.json: fy5-17-L2-05.text | b) Kuinka paksu on kudoskerros, jota rajaavat piikkejä 2 ja 3 vastaavat rajapinnat? | b) Kuinka paksu on piikkejä 2 ja 3 vastaavien rajapintojen välissä oleva kudoskerros? | vaikeaselkoinen sivulause | A |
| 22 | exercises/exercises.json: fy5-17-L2-06.text | Levyn paikkaa muutetaan neljä kertaa (esimerkkiaineisto). | Mittaus tehdään neljällä eri etäisyydellä (esimerkkiaineisto). | neljä mittausta, ei neljää siirtoa | A |
| 23 | exercises/exercises.json: fy5-17-L2-10.text | Vertaa järistyksen magnitudia siihen magnitudien väliin, jonka sivu kertoo Suomen maanjäristyksille. | Vertaa järistyksen magnitudia siihen vaihteluväliin, jonka sivu ilmoittaa Suomen maanjäristyksille. | väärä sana: kertoa jollekin väli | A |
| 24 | exercises/exercises.json: fy5-17-L2-10.text | Kerro myös, kuinka monta kilometriä yksi sekunti saapumisaikojen eroa tällöin vastaa. | Kerro myös, kuinka monen kilometrin matkaa yhden sekunnin ero saapumisajoissa tällöin vastaa. | sekava rakenne | A |
| 25 | exercises/exercises.json: fy5-17-L3-04.text | Asema C ratkaisee, kumpi kahdesta mahdollisesta paikasta on oikea. | Päättele aseman C etäisyyden avulla, kumpi kahdesta mahdollisesta paikasta on oikea. | ohje puuttuu, asema tekijänä | A |
| 26 | exercises/exercises.json: fy5-17-L3-05.text | Oletetaan, että syvyys on jokaisella osuudella vakio, aallonpituus on valtamerellä noin $200\,\text{km}$ ja rannikollakin yli $10\,\text{km}$, eli kaikilla osuuksilla paljon suurempi kuin veden syvyys, ja että aallon nopeus noudattaa kaavaa $v = \sqrt{g h}$. | Oletetaan, että syvyys on jokaisella osuudella vakio ja että aallon nopeus on $v = \sqrt{g h}$. Aallonpituus on valtamerellä noin $200\,\text{km}$ ja rannikollakin yli $10\,\text{km}$ eli kaikilla osuuksilla paljon suurempi kuin veden syvyys. | ylipitkä virke | A |
| 27 | exercises/exercises.json: fy5-17-L3-05.text | selitä, miksi lyhyin osuus vie kuitenkin yli puolet osuuden 1 ajasta. Perustele myös, miksi kaava on käypä viimeisellä osuudella. | selitä, miksi lyhimmän osuuden kulkuaika on silti yli puolet osuuden 1 kulkuajasta. Perustele myös, miksi kaava pätee viimeisellä osuudella. | vie yli puolet osuuden ajasta | A |
| 28 | exercises/solutions.md: fy5-17-L1-04 | Muutaman metrin päässä oleva perhonen on lepakolle tyypillinen saalistusetäisyys. | Muutama metri on lepakolle tyypillinen saalistusetäisyys. | perhonen ei ole etäisyys | A |
| 29 | exercises/solutions.md: fy5-17-L1-05 | Syvyys on $80$ kertaa pienempi, joten nopeuden pitäisi olla noin $\sqrt{80} \approx 9$ kertaa pienempi | Syvyys on $\tfrac{1}{80}$ syvän meren syvyydestä, joten nopeuden pitäisi olla noin $\tfrac{1}{\sqrt{80}} \approx \tfrac{1}{9}$ nopeudesta syvässä meressä | "n kertaa" + komparatiivi on monitulkintainen | A |
| 30 | exercises/solutions.md: fy5-17-L2-01 | (nopeuksien tarkkuus $7{,}0$ ja $4{,}0$ rajoittaisi kahteen merkitsevään numeroon, $170\,\text{km}$; annetaan $168\,\text{km}$ välituloksen kanssa) | (nopeudet $7{,}0\,\text{km/s}$ ja $4{,}0\,\text{km/s}$ on annettu kahdella merkitsevällä numerolla, joten pyöristetty tulos on $170\,\text{km}$; $168\,\text{km}$ on pyöristämätön tulos) | käsittämätön: välituloksen kanssa | A |
| 31 | exercises/solutions.md: fy5-17-L2-03 | yhden sekunnin aikana mahtuu enintään sekunti jaettuna tällä ajalla pulssia. | yhteen sekuntiin mahtuvien pulssien enimmäismäärä saadaan, kun sekunti jaetaan tällä ajalla. | kieliopiton lause | A! |
| 32 | exercises/solutions.md: fy5-17-L2-06 | Pitkä etäisyys ja pitkä aika kasvavat samassa suhteessa, | Etäisyys ja kulkuaika kasvavat samassa suhteessa, | pitkä aika ei kasva | A |
| 33 | exercises/solutions.md: fy5-17-L3-05 | Osuus 3 on $15$ kertaa lyhyempi kuin osuus 1, mutta nopeus siellä on vain $22{,}15\,\text{m/s}$ eli noin $9$ kertaa pienempi kuin $198{,}1\,\text{m/s}$ | Osuuden 3 pituus on viidestoistaosa osuuden 1 pituudesta, mutta nopeus osuudella 3 on vain $22{,}15\,\text{m/s}$ eli noin yhdeksäsosa nopeudesta $198{,}1\,\text{m/s}$ | "n kertaa" + komparatiivi on monitulkintainen | A |
| 34 | exercises/solutions.md: fy5-17-L1-09 | Aika $20\,\text{ms}$ on sovittu tarkaksi, | Aikaa $20\,\text{ms}$ pidetään tarkkana, | sovittu tarkaksi: outo | A |
| 35 | exercises/solutions.md: fy5-17-L1-09 | noin $\pm 4\,\%$ tarkkuudella. | noin $\pm 4\,\%$:n tarkkuudella. | sijapääte puuttuu | A |
| 36 | exit-ticket.json: [0].a | eli kymmeniä kertoja suurempi, jolloin | eli moninkertainen hyönteisen kokoon verrattuna, jolloin | "n kertaa" + komparatiivi on monitulkintainen | A |
| 37 | kalvot.json: luotain.left[2].p | Nopeus on nyt **veden** äänen nopeus, noin $1400\text{–}1500\,\text{m/s}$. | Nopeus on nyt äänen nopeus **vedessä**, noin $1400\text{–}1500\,\text{m/s}$. | veden äänen nopeus | A |

### Esimerkkikoe (koe)

| Id | Paikka | Nyt | Ehdotus | Syy | Luokka |
| --- | --- | --- | --- | --- | --- |
| 1 | tasks.json: fy5-k1.text | Oikea vastaus on $2$ p, väärä tai puuttuva $0$ p. | Oikeasta vastauksesta saa $2$ p, väärästä tai puuttuvasta $0$ p. | vastaus ei ole pisteitä | A |
| 2 | tasks.json: fy5-k1.c.options[3] | Ovi työntää suoraan pyrkivää matkustajaa kohti kaarteen keskipistettä. | Matkustaja pyrkii jatkamaan suoraan, ja ovi työntää häntä kohti kaarteen keskipistettä. | luetaan: ovi työntää suoraan | A |
| 3 | tasks.json: fy5-k3.source_note; myös ['tasks.json fy5-k2, k4, k5, k6, k7 source_note: laadittu esimerkiksi'] | Satelliitti ja sen rata on laadittu esimerkiksi; | Satelliitti ja sen rata on keksitty tätä tehtävää varten; | esimerkiksi luetaan: muun muassa | A |
| 4 | tasks.json: fy5-k3.d.text | Arvioi, milloin ympyräratamalli ei enää kuvaa satelliitin liikettä. | Arvioi, millaisessa tilanteessa ympyräratamalli ei enää kuvaa satelliitin liikettä. | milloin: kysytäänkö ajankohtaa | A |
| 5 | tasks.json: fy5-k6.a.text | Mikä matka ääni kulkee ajassa $t$? | Minkä matkan ääni kulkee ajassa $t$? | objektin sija väärä | A |
| 6 | tasks.json: fy5-k6.b.criteria[4].detail; myös ['solutions.md fy5-k6 b Mallivastaus'] | Origon kautta kulkeva suora, koska nollamatkan kulkemiseen kuluu nolla aikaa. | Origon kautta kulkeva suora, koska kuljettu matka on nolla, kun aika on nolla. | kuluu nolla aikaa: kömpelö | A |
| 7 | tasks.json: fy5-k6.d.text | Kaiku heikkenee etäisyyden kasvaessa: kuinka monta desibeliä kaiun intensiteettitaso on pisimmällä etäisyydellä pienempi kuin lyhimmällä? | Kaiku heikkenee etäisyyden kasvaessa. Laske, kuinka monta desibeliä pienempi kaiun intensiteettitaso on pisimmällä etäisyydellä kuin lyhimmällä. | pyyntö hukkuu, sanajärjestys | A |
| 8 | tasks.json: fy5-k6.d.text | Mitä tulokset kertovat sopivasta etäisyydestä? | Millainen etäisyys mittaukseen kannattaa tulosten perusteella valita? Perustele. | kysymys epämääräinen | B! |
| 9 | tasks.json: fy5-k6.e.text; myös ['solutions.md fy5-k6 e Kysytty'] | miksi pylväs ei antanut kaikua. | miksi pylväästä ei kuulunut kaikua. | pylväs ei anna kaikua | A |
| 10 | tasks.json: fy5-k7.source_note | Tulppien vaimennuksen $10\,\text{dB}$:n vähennys on tehtävän oletus; käytössä mitattu vaimennus jää yleisesti valmistajan arvoa pienemmäksi. | Tehtävässä oletetaan, että tulppien todellinen vaimennus on $10\,\text{dB}$ valmistajan arvoa pienempi. Käytössä mitattu vaimennus on yleensä pienempi kuin valmistajan ilmoittama. | raskas genetiiviketju | A |
| 11 | tasks.json: fy5-k7.text | Puolittuminen pätee jatkuvasti myös askelten osille, ja tehtävässä samaa sääntöä käytetään korvalle tulevaan tasoon kuulonsuojainten alla. | Sääntöä voi käyttää myös silloin, kun nousu ei ole $3\,\text{dB}$:n monikerta. Kun kuulonsuojaimet ovat käytössä, sääntöä sovelletaan korvalle tulevaan tasoon. | opiskelija ei ymmärrä: askelten osille | A! |
| 12 | tasks.json: fy5-k7.b.text | Kuinka pitkässä ajassa järjestyksenvalvojalle kertyisi lavan edessä ilman kuulonsuojaimia vertailuannos? | Kuinka pitkässä ajassa vertailuannos kertyisi järjestyksenvalvojalle lavan edessä ilman kuulonsuojaimia? | subjekti liian kaukana | A |
| 13 | tasks.json: fy5-k7.e.text | Laske kupusuojainten antama annos neljän tunnin vuorosta. | Laske, kuinka suuri annos neljän tunnin vuorosta kertyy kupusuojaimia käytettäessä. | suojaimet eivät anna annosta | A |
| 14 | solutions.md: fy5-k1 a | Järjestys $M_2 > M_3 > M_1$ vertaa pelkkiä voimia ja $M_1 = M_3 > M_2$ pelkkiä etäisyyksiä. | Järjestys $M_2 > M_3 > M_1$ saadaan, jos verrataan pelkkiä voimia, ja $M_1 = M_3 > M_2$, jos verrataan pelkkiä etäisyyksiä. | järjestys tekijänä | A |
| 15 | solutions.md: fy5-k1 e | kuvaaja laskee jyrkimmin: nopeus on suurin negatiivinen. | kuvaaja laskee jyrkimmin: nopeus on negatiivinen ja sen suuruus on suurimmillaan. | suurin negatiivinen: epäselvä | A |
| 16 | solutions.md: fy5-k1 e | kiihtyvyys on suurin negatiivinen silloin, kun poikkeama on suurin positiivinen. | kiihtyvyys on negatiivinen ja suuruudeltaan suurimmillaan silloin, kun poikkeama on suurimmillaan positiiviseen suuntaan. | suurin negatiivinen: epäselvä | A |
| 17 | solutions.md: fy5-k1 f | Vaihtoehto, jossa jaksonaika kaksinkertaistuu, olettaa pidemmän matkan vievän enemmän aikaa, | Vaihtoehto, jossa jaksonaika kaksinkertaistuu, perustuu oletukseen, että pidempi matka vie enemmän aikaa, | vaihtoehto ei oleta | A |
| 18 | solutions.md: fy5-k1 f | Nelinkertaistuva on energia, ei nopeus. | Energia nelinkertaistuu, nopeus ei. | luonnoton rakenne | A |
| 19 | solutions.md: j) | kaksi kertaa enemmän energiaa | kaksi kertaa niin paljon energiaa | "n kertaa" + komparatiivi on monitulkintainen | A |
| 20 | solutions.md: fy5-k4 a Periaate | Käsin ajanotossa epävarmuus syntyy | Käsin tehdyssä ajanotossa epävarmuus syntyy | määrite puuttuu | A |
| 21 | solutions.md: fy5-k4 b Mallivastaus | ja mitattu $l$ eroaa siitä lisäyksellä. | ja mitattu $l$ on sitä pallon säteen verran lyhyempi. | käsittämätön: eroaa lisäyksellä | A! |
| 22 | solutions.md: fy5-k4 d | Kulmakertoimesta määrittäminen poistaa siis tämän systemaattisen virheen, | Kun $g$ määritetään kulmakertoimesta, tämä systemaattinen virhe siis poistuu, | objekti puuttuu: minkä määrittäminen | A |
| 23 | solutions.md: fy5-k6 d Vastaus | Pitkä etäisyys on siis tarkempi, | Mittaus on siis tarkempi pitkällä etäisyydellä, | etäisyys ei ole tarkka | A |
| 24 | solutions.md: fy5-k6 d Vastaus | Sopiva etäisyys on siis niin pitkä kuin kaiku vielä erottuu selvästi taustamelusta: | Sopiva etäisyys on siis pisin etäisyys, jolla kaiku vielä erottuu selvästi taustamelusta: | vertailurakenne kieliopiton | A |
| 25 | solutions.md: fy5-k6 e Mallivastaus | Kapuloiden äänen aallonpituudet ovat $\tfrac{336\,\text{m/s}}{3000\,\text{Hz}} \approx 0{,}11\,\text{m}$ ja $\tfrac{336\,\text{m/s}}{300\,\text{Hz}} \approx 1{,}1\,\text{m}$ välillä. | Kapuloiden äänen aallonpituudet ovat välillä $0{,}11$–$1{,}1\,\text{m}$, sillä $\tfrac{336\,\text{m/s}}{3000\,\text{Hz}} \approx 0{,}11\,\text{m}$ ja $\tfrac{336\,\text{m/s}}{300\,\text{Hz}} \approx 1{,}1\,\text{m}$. | sijapäätteet puuttuvat | A |
| 26 | solutions.md: fy5-k7 b Järkevyys | ja annos olisi jäänyt vertailuannoksen alle. | ja annos jäisi vertailuannoksen alle. | aikamuoto vaihtuu | A |
| 27 | solutions.md: fy5-k7 c Periaate | Tulppien kanssa korvalle tuleva taso verrataan neljän tunnin vertailutasoon. | Tulppien kanssa korvalle tulevaa tasoa verrataan neljän tunnin vertailutasoon. | verrata vaatii partitiivin | A |
| 28 | solutions.md: fy5-k7 e Järkevyys | annos pienenee noin $2^{4{,}33} \approx 20$-osaan b-kohdan $200\,\%$:sta, noin $10\,\%$:iin. | annos pienenee b-kohdan $200\,\%$:sta noin kahdeskymmenesosaan ($2^{4{,}33} \approx 20$) eli noin $10\,\%$:iin. | 20-osaan: kieliopiton | A |
| 29 | solutions.md: fy5-k7 Yleisiä virheitä | tai vertailuaikaa kaksinkertaistetaan väärään suuntaan. | tai vertailuaika kaksinkertaistetaan, vaikka se pitäisi puolittaa. | kaksinkertaistaa väärään suuntaan | A |

### Sovella itsenäisesti (sovella)

| Id | Paikka | Nyt | Ehdotus | Syy | Luokka |
| --- | --- | --- | --- | --- | --- |
| 1 | tasks.json: fy5-s1.text | on kohtisuorassa puomin pystytasoa vastaan, kuvassa se näkyy pisteenä. | on kohtisuorassa puomin pystytasoa vastaan. Kuvassa se näkyy pisteenä. | kaksi päälausetta pilkulla | A |
| 2 | tasks.json: fy5-s1.c.text | Kuinka paljon vastapainoa voi enintään lisätä, ja kuinka suuri kärjen suurin kuorma silloin on? | Kuinka paljon vastapainoa voi enintään lisätä, ja kuinka suuren kuorman puomin kärjestä voi silloin enintään nostaa? | kuinka suuri suurin kuorma | A |
| 3 | tasks.json: fy5-s1.e.text | Onko kallistumisella merkitystä? | Onko kallistumisella merkitystä nostotyön kannalta? Perustele. | epäselvä: merkitystä mihin | B! |
| 4 | tasks.json: fy5-s2.text | Taulukossa ovat niiden ja Jupiteria lähempänä kiertävän pienen Amalthea-kuun ratojen keskimääräiset säteet $r$ Jupiterin keskipisteestä mitattuina ja kiertoajat $T$. | Taulukossa on näiden kuiden ja pienen Amalthea-kuun kiertoajat $T$ ja ratojen keskimääräiset säteet $r$ Jupiterin keskipisteestä mitattuina. Amalthea kiertää lähempänä Jupiteria kuin muut taulukon kuut. | raskas määriteketju | A |
| 5 | tasks.json: fy5-s2.c.text | Luotain halutaan kiertämään päiväntasaajan yläpuolella ympyrärataa niin, | Luotaimen halutaan kiertävän päiväntasaajan yläpuolella ympyrärataa niin, | haluta-verbin rakenne | A |
| 6 | tasks.json: fy5-s3.text | Lisäksi ryhmä ripusti jouseen levossa $200\,\text{g}$:n punnuksen ja mittasi, että jousi venyi $9{,}8\,\text{cm}$. | Lisäksi ryhmä ripusti jouseen $200\,\text{g}$:n punnuksen ja mittasi, että punnuksen ollessa levossa jousi oli venynyt $9{,}8\,\text{cm}$. | levossa väärässä paikassa | A |
| 7 | tasks.json: fy5-s3.a.text | Piirrä värähtelymittauksista kuvaaja, jonka pisteisiin sopii suora, ja sovita siihen malli. | Valitse akseleille suureet, joilla mittauspisteet asettuvat suoralle. Piirrä kuvaaja ja sovita pisteisiin suora. | epäselvä pyyntö: siihen malli | A! |
| 8 | tasks.json: fy5-s4.d.text | Pillien edessä $4{,}0\,\text{m}$:n etäisyydellä mitattiin urkujen soidessa täysillä melumittarilla äänitasoksi $88\,\text{dB}$. | Kun urut soivat täysillä, melumittari näytti $4{,}0\,\text{m}$:n etäisyydellä pillien edessä äänitasoa $88\,\text{dB}$. | luetaan: soidessa melumittarilla | A |
| 9 | tasks.json: fy5-s4.d.text | Arvioi, kuinka pitkässä ajassa urkurille kertyy sama energia-annos kuin kahdeksan tunnin altistuksessa työmelun ylemmän toiminta-arvon $85\,\text{dB}$ tasolla. | Arvioi, kuinka pitkässä ajassa urkurille kertyy sama energia-annos kuin kahdeksassa tunnissa tasolla $85\,\text{dB}$ (työmelun ylempi toiminta-arvo). | raskas genetiiviketju | A |
| 10 | tasks.json: fy5-s4.e.text | Arvioi d-kohdan mallin oletuksia kirkossa. | Arvioi, miten hyvin d-kohdan mallin oletukset toteutuvat kirkossa. | tehtävä jää epäselväksi | A! |
| 11 | solutions.md: fy5-s1 a Järkevyys | Kevyt kuorma joutuu kauas, ja kohta on puomin $40\,\text{m}$:n pituuden sisällä. | Kevyt kuorma on siksi vietävä kauas tornista. Laskettu etäisyys on pienempi kuin vaunun suurin etäisyys $40\,\text{m}$, joten kohta on mahdollinen. | kuorma joutuu; pituuden sisällä | A |
| 12 | solutions.md: fy5-s1 d | Siksi se jää ympyrän ulkoreunalle ja vaijeri kallistuu, | Siksi se ajautuu vaunun ympyräradan ulkopuolelle ja vaijeri kallistuu, | epäselvä: minkä ympyrän reuna | A |
| 13 | solutions.md: fy5-s1 d | vain sen verran, että vaijeri voi kääntää sitä. | vain sen verran, että vaijeri voi kääntää sen liikesuuntaa. | epäselvä viittaus: sitä | A |
| 14 | solutions.md: fy5-s1 Yleisiä virheitä | käytetään kierrosajan sijaan kierrostaajuutta väärin tai lasketaan | sijoitetaan kierrosajan paikalle kierrostaajuus tai lasketaan | kaksi rakennetta sekoittunut | A |
| 15 | solutions.md: fy5-s2 d | hyvin eri massaiset kuut ovat samalla suoralla. | massaltaan hyvin erilaiset kuut ovat samalla suoralla. | eri massaiset: kömpelö | A |
| 16 | solutions.md: fy5-s2 d | Jupiterin massa vetää kuin se olisi keskipisteeseen keskittynyt, | Jupiter vetää kuuta niin kuin sen koko massa olisi keskipisteessä, | käännöksen makuinen | A |
| 17 | solutions.md: fy5-s3 c | Kymmenen jakson ajasta se on jaksonajassa vain $0{,}02\,\text{s}$, mikä on syy mitata kymmenen jaksoa. | Kun kymmenen jakson aika jaetaan kymmenellä, jaksonajan epävarmuudeksi jää vain $0{,}02\,\text{s}$. Siksi mitataan kymmenen jaksoa. | vaikeaselkoinen | A |
| 18 | solutions.md: fy5-s4 e Kysytty | todellisen altistuksen suunta ja luotettava tapa selvittää se | onko todellinen altistus arviota suurempi vai pienempi, ja luotettava tapa selvittää se | altistuksella ei ole suuntaa | A |

### Rutiinitehtävät (rutiinit)

| Id | Paikka | Nyt | Ehdotus | Syy | Luokka |
| --- | --- | --- | --- | --- | --- |
| 1 | fy5-r-aaltokuvaaja.json: variantit.nopeus.tilanne.* (6 kohtaa); myös variantit nopeus-b, nopeus-c, taajuus, taajuus-b, taajuus-c | Kuvaaja on valokuva narusta, jossa etenee aalto. | Kuvaaja esittää narun muotoa yhdellä hetkellä, kun narussa etenee aalto. | kuvaaja ei ole valokuva | A |
| 2 | fy5-r-aaltokuvaaja.json: virheet.puolikas | Aallonpituus on huipusta seuraavaan huippuun. | Aallonpituus on matka huipusta seuraavaan huippuun. | "matka" puuttuu | A |
| 3 | fy5-r-gravitaatio.json: variantit.pallot.ratkaisu[1] | kaksi kappaletta vetää toisiaan voimalla, joka heikkenee etäisyyden neliössä. | kaksi kappaletta vetää toisiaan voimalla, joka on kääntäen verrannollinen etäisyyden neliöön. | "heikkenee neliössä" käännösmäinen | A |
| 4 | fy5-r-gravitaatio.json: virheet.ei-neliota; myös fy5-r-intensiteetti.json virheet.ei-neliota; fy5-r-putoamiskiihtyvyys.json virheet.ei-neliota; fy5-r-varahtelykuvaaja.json virheet.pii | Gravitaatiolaissa etäisyys korotetaan toiseen. | Gravitaatiolaissa etäisyys korotetaan toiseen potenssiin. | "potenssiin" puuttuu | A |
| 5 | fy5-r-intensiteetti.json: variantit.teho.kysymys | Mikä on äänen intensiteetti ${{r}}\,\text{m}$ päässä lähteestä? | Mikä on äänen intensiteetti ${{r}}\,\text{m}$:n päässä lähteestä? | genetiivi puuttuu | A |
| 6 | fy5-r-interferenssi.json: variantit.vahvistava.tilanne.l400 (6 kohtaa); myös variantit.heikentava.tilanne | Piste P on $s_1={{s1}}\,\text{m}$ päässä lähteestä $S_1$ ja $s_2={{s2}}\,\text{m}$ päässä lähteestä $S_2$. | Pisteen P etäisyys lähteestä $S_1$ on $s_1={{s1}}\,\text{m}$ ja lähteestä $S_2$ $s_2={{s2}}\,\text{m}$. | genetiivi puuttuu | A |
| 7 | fy5-r-interferenssi.json: variantit.heikentava.ratkaisu[5] | osamäärä on kokonaisluku ja puoli. | osamäärä on puoli enemmän kuin kokonaisluku. | "kokonaisluku ja puoli" epäselvä | A |
| 8 | fy5-r-interferenssi.json: virheet.vaarin | kokonaisluku tarkoittaa vahvistavaa, kokonaisluku ja puoli heikentävää. | kokonaisluku tarkoittaa vahvistavaa interferenssiä. Jos osamäärä on puoli enemmän kuin kokonaisluku, interferenssi on heikentävä. | vaikealukuinen, pääsana puuttuu | A |
| 9 | fy5-r-jarjistys.json: variantit.asema.ratkaisu[1] | ja hitaampi S-aalto myöhästyy. | ja hitaampi S-aalto saapuu myöhemmin. | aalto ei myöhästy | A |
| 10 | fy5-r-kaiku.json: variantit.ultraaani.tilanne.* | ${{t}}\,\mu\text{s}$ kuluttua lähettämisestä. | ${{t}}\,\mu\text{s}$:n kuluttua lähettämisestä. | genetiivi puuttuu | A |
| 11 | fy5-r-kaiku.json: variantit.luotain.tilanne.* (2 kohtaa); myös variantit.lepakko.tilanne | ${{t}}\,\text{ms}$ kuluttua lähettämisestä. | ${{t}}\,\text{ms}$:n kuluttua lähettämisestä. | genetiivi puuttuu | A |
| 12 | fy5-r-melualtistus.json: variantit.aika.kysymys | Kuinka pitkä on vertailuaika tällä melutasolla? | Kuinka pitkä on vertailuaika eli aika, jossa altistus saavuttaa ylemmän toiminta-arvon tällä melutasolla? | vertailuaikaa ei selitetä | B! |
| 13 | fy5-r-ratanopeus.json: variantit.karuselli.ratkaisu[6] | Kierroksen matka $2\pi r$ on yli kuusinkertainen säteeseen nähden, ja $v\,T$ antaa sen takaisin. | Tulo $v\,T$ on yhden kierroksen matka $2\pi r$, joka on yli kuusinkertainen säteeseen verrattuna. | "antaa sen takaisin" epäselvä | A |
| 14 | fy5-r-ratanopeus.json: virheet.cm | Muunna senttimetrit metreiksi ennen kuin annat | Muunna senttimetrit metreiksi, ennen kuin annat | pilkku puuttuu | A |
| 15 | fy5-r-satelliitti.json: variantit.nopeus.tilanne.* (2 kohtaa); myös variantit.kiertoaika.tilanne | ympyrärataa ${{h}}\,\text{km}$ korkeudella. | ympyrärataa ${{h}}\,\text{km}$:n korkeudella. | genetiivi puuttuu | A |
| 16 | fy5-r-seisova-aalto.json: virheet.perustaajuus | Laske kuvasta, kuinka monta puolta aallonpituutta kielessä on. | Laske kuvasta, kuinka monta puolikasta aallonpituutta kielessä on. | "monta puolta" luetaan väärin | A |
| 17 | fy5-r-tukivoimat.json: variantit.tuki1.tilanne.* (2 kohtaa); myös variantit.tuki2.tilanne | Tuki 1 on ${{r1}}\,\text{m}$ ja tuki 2 ${{r2}}\,\text{m}$ päässä lankun painopisteestä. | Tuki 1 on ${{r1}}\,\text{m}$:n ja tuki 2 ${{r2}}\,\text{m}$:n päässä lankun painopisteestä. | genetiivi puuttuu | A |
| 18 | fy5-r-varahtelykuvaaja.json: variantit.massa.ratkaisu[1] (3 kohtaa); myös variantit massa-b, massa-c | Se luetaan kuvasta ja yhdistetään jousivärähtelijän jaksonaikaan. | Se luetaan kuvasta ja sijoitetaan jousivärähtelijän jaksonajan kaavaan. | jaksonaika yhdistetään jaksonaikaan | A |

