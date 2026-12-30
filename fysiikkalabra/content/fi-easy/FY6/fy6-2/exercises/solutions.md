## fy6-2-L1-01
**Annettu:** lukema $U = 12{,}46\,\text{V}$ alueella $20\,\text{V}$, resoluutio $r = 0{,}01\,\text{V}$, virheraja $\pm(0{,}5\,\% + 2\ \text{numeroa})$
**Kysytty:** lukeman virheraja $\Delta U$ voltteina
**Periaate:** Valmistajan ilmoittama virheraja koostuu kahdesta osasta. Toinen osa on osuus lukemasta. Toinen osa on muutama viimeisen numeron askel. Yksi ”numero” tarkoittaa alueen resoluutiota. Se on pienin askel, jonka näyttö voi ottaa. Tässä se on $0{,}01\,\text{V}$.
**Kaava:** $\Delta U = p \cdot U + n \cdot r$
**Muunnokset:** $p = 0{,}5\,\% = 0{,}005$. Muita muunnoksia ei tarvita, koska lukema ja resoluutio ovat voltteina.
**Sijoitus:** $\Delta U = 0{,}005 \cdot 12{,}46\,\text{V} + 2 \cdot 0{,}01\,\text{V} = 0{,}0623\,\text{V} + 0{,}02\,\text{V} = 0{,}0823\,\text{V}$
**Vastaus:** $0{,}08\,\text{V}$. Vastauksessa on yksi merkitsevä numero, koska virheraja pyöristetään kuten virhearvio. Laskimen arvo on $0{,}0823\,\text{V}$.
**Järkevyys:** Prosenttiosa on noin puolet sadasosasta $12\,\text{V}$:sta eli noin $0{,}06\,\text{V}$. Kaksi askelta lisää $0{,}02\,\text{V}$. Yhteensä tulee noin $0{,}08\,\text{V}$. Virheraja on alle prosentti lukemasta. Se sopii hyvään mittariin.

## fy6-2-L1-02
**Annettu:** lukema $I = 146{,}3\,\text{mA}$ alueella $200\,\text{mA}$, resoluutio $r = 0{,}1\,\text{mA}$, virheraja $\pm(1{,}0\,\% + 2\ \text{numeroa})$
**Kysytty:** lukeman virheraja $\Delta I$ milliampeereina
**Periaate:** Virheraja on prosenttiosuus lukemasta ja siihen lisätty kaksi viimeisen numeron askelta. Alueella $200\,\text{mA}$ viimeinen numero on milliampeerin kymmenesosa. Yksi askel on siis $0{,}1\,\text{mA}$.
**Kaava:** $\Delta I = p \cdot I + n \cdot r$
**Muunnokset:** $p = 1{,}0\,\% = 0{,}010$. Lukema ja resoluutio ovat jo milliampeereina.
**Sijoitus:** $$\begin{aligned} \Delta I &= 0{,}010 \cdot 146{,}3\,\text{mA} \\ &+ 2 \cdot 0{,}1\,\text{mA} \\ &= 1{,}463\,\text{mA} + 0{,}2\,\text{mA} \\ &= 1{,}663\,\text{mA} \end{aligned}$$
**Vastaus:** $1{,}7\,\text{mA}$. Vastauksessa on kaksi merkitsevää numeroa, koska virherajan ensimmäinen numero on 1.
**Järkevyys:** Prosentti $146\,\text{mA}$:sta on noin $1{,}5\,\text{mA}$. Numeroiden osuus $0{,}2\,\text{mA}$ on sitä pienempi, koska lukema on lähellä alueen ylärajaa. Tulos on vähän yli prosentin lukemasta.

## fy6-2-L1-03
**Annettu:** lukema $U = 8{,}00\,\text{V}$, virheraja $\Delta U = 0{,}06\,\text{V}$
**Kysytty:** suhteellinen virheraja $s$ prosentteina
**Periaate:** Suhteellinen virheraja kertoo, kuinka suuri osa lukemasta virheraja on. Sen avulla voi verrata erisuuruisten mittausten tarkkuutta.
**Kaava:** $s = \dfrac{\Delta U}{U}$
**Muunnokset:** Muunnoksia ei tarvita. Molemmat ovat voltteina, ja yksikkö supistuu. Tulos kerrotaan sadalla, jotta se saadaan prosentteina.
**Sijoitus:** $s = \dfrac{0{,}06\,\text{V}}{8{,}00\,\text{V}} = 0{,}0075 = 0{,}75\,\%$
**Vastaus:** $0{,}8\,\%$. Vastauksessa on yksi merkitsevä numero, kuten virherajassa $0{,}06\,\text{V}$.
**Järkevyys:** Prosentti $8\,\text{V}$:sta olisi $0{,}08\,\text{V}$. Virheraja $0{,}06\,\text{V}$ on vähän pienempi. Tuloksen pitää siis olla vähän alle $1\,\%$, ja $0{,}8\,\%$ on.

## fy6-2-L1-04
**Annettu:** haaraton piiri, jossa paristo, lamppu ja vastus ovat peräkkäin. Virta pariston ja lampun välissä on $I = 0{,}180\,\text{A}$.
**Kysytty:** virtamittarin lukema lampun ja vastuksen välissä ampeereina
**Periaate:** Haarattomassa piirissä virta on joka kohdassa sama. Varausta ei katoa eikä kerry mihinkään. Siksi jokaisen poikkileikkauksen läpi kulkee sekunnissa yhtä paljon varausta. Lamppu muuttaa sähköenergiaa valoksi ja hehkulangan sisäenergiaksi. Lamppu ei kuitenkaan kuluta virtaa.
**Kaava:** $I_\text{jälkeen} = I_\text{ennen}$
**Muunnokset:** Muunnoksia ei tarvita, koska virta on ampeereina.
**Sijoitus:** $I_\text{jälkeen} = 0{,}180\,\text{A}$
**Vastaus:** $0{,}180\,\text{A}$. Vastauksessa on kolme merkitsevää numeroa, kuten mittarin lukemassa.
**Järkevyys:** Jos lampun jälkeen kulkisi pienempi virta, lamppuun kertyisi koko ajan lisää varausta. Sellaista ei havaita. Simulaatiossa virtamittari näytti molemmissa kohdissa saman lukeman.

## fy6-2-L1-05
**Annettu:** lukema $U = 1{,}587\,\text{V}$ alueella $2\,\text{V}$, resoluutio $r = 0{,}001\,\text{V}$, virheraja $\pm(0{,}5\,\% + 2\ \text{numeroa})$
**Kysytty:** lukeman virheraja $\Delta U$ voltteina
**Periaate:** Valmistajan virheraja on osuus lukemasta ja siihen lisätty kaksi viimeisen numeron askelta. Alueella $2\,\text{V}$ näytössä on kolme desimaalia. Askel on siis $0{,}001\,\text{V}$.
**Kaava:** $\Delta U = p \cdot U + n \cdot r$
**Muunnokset:** $p = 0{,}5\,\% = 0{,}005$. Lukema ja resoluutio ovat voltteina.
**Sijoitus:** $\Delta U = 0{,}005 \cdot 1{,}587\,\text{V} + 2 \cdot 0{,}001\,\text{V} = 0{,}007935\,\text{V} + 0{,}002\,\text{V} = 0{,}009935\,\text{V}$
**Vastaus:** $0{,}010\,\text{V}$ eli $10\,\text{mV}$. Laskimen arvo $0{,}009935\,\text{V}$ pyöristyy yhteen merkitsevään numeroon $0{,}01\,\text{V}$. Sen ensimmäinen numero on 1, joten virheraja ilmoitetaan kahdella numerolla.
**Järkevyys:** Puoli prosenttia $1{,}6\,\text{V}$:sta on noin $8\,\text{mV}$. Kaksi askelta lisää $2\,\text{mV}$. Yhteensä tulee noin $10\,\text{mV}$. Alueella $20\,\text{V}$ pelkkä numeroiden osuus olisi $20\,\text{mV}$. Pieni alue on tässä selvästi tarkempi.

## fy6-2-L2-01
**Annettu:** lukema $I = 0{,}35\,\text{A}$ alueella $10\,\text{A}$, resoluutio $r = 0{,}01\,\text{A}$, virheraja $\pm(2{,}0\,\% + 3\ \text{numeroa})$
**Kysytty:** suhteellinen virheraja $\dfrac{\Delta I}{I}$ prosentteina
**Periaate:** Ensin lasketaan virheraja valmistajan ilmoituksesta. Se on osuus lukemasta ja kolme viimeisen numeron askelta. Sitten virherajaa verrataan lukemaan. Jos lukema on pieni alueeseen verrattuna, numeroiden osuus on suuri.
**Kaava:** $$\begin{aligned} \Delta I &= p \cdot I + n \cdot r \\ \dfrac{\Delta I}{I} &= \dfrac{p \cdot I + n \cdot r}{I} \end{aligned}$$
**Muunnokset:** $p = 2{,}0\,\% = 0{,}020$. Kaikki virrat ovat ampeereina.
**Sijoitus:** $\Delta I = 0{,}020 \cdot 0{,}35\,\text{A} + 3 \cdot 0{,}01\,\text{A} = 0{,}007\,\text{A} + 0{,}03\,\text{A} = 0{,}037\,\text{A}$, joten $\dfrac{\Delta I}{I} = \dfrac{0{,}037\,\text{A}}{0{,}35\,\text{A}} = 0{,}106 = 10{,}6\,\%$
**Vastaus:** noin $11\,\%$. Vastauksessa on kaksi merkitsevää numeroa, koska ensimmäinen numero on 1.
**Järkevyys:** Kolme askelta eli $0{,}03\,\text{A}$ on jo lähes kymmenesosa lukemasta $0{,}35\,\text{A}$. Prosenttiosa lisää siihen vähän. Virta $0{,}35\,\text{A}$ ei mahdu alueelle $200\,\text{mA}$. Alue $10\,\text{A}$ on siis tässä pienin sopiva alue. Virheraja on silti lähes $11\,\%$, koska lukema on pieni alueeseen nähden. Suurille virroille tarkempi alue auttaisi.

## fy6-2-L2-02
**Annettu:** lukema $I = 0{,}0875\,\text{A}$ alueella $200\,\text{mA}$, resoluutio $r = 0{,}1\,\text{mA}$, virheraja $\pm(1{,}0\,\% + 2\ \text{numeroa})$
**Kysytty:** lukeman virheraja $\Delta I$ ampeereina
**Periaate:** Virheraja on osuus lukemasta ja siihen lisätty kaksi viimeisen numeron askelta. Lukema ja resoluutio on ilmoitettu eri yksiköissä. Siksi ne muutetaan samaan yksikköön ennen yhteenlaskua.
**Kaava:** $\Delta I = p \cdot I + n \cdot r$
**Muunnokset:** $p = 1{,}0\,\% = 0{,}010$ ja $r = 0{,}1\,\text{mA} = 0{,}1 \cdot 0{,}001\,\text{A} = 0{,}0001\,\text{A}$
**Sijoitus:** $$\begin{aligned} \Delta I &= 0{,}010 \cdot 0{,}0875\,\text{A} \\ &+ 2 \cdot 0{,}0001\,\text{A} \\ &= 0{,}000875\,\text{A} + 0{,}0002\,\text{A} \\ &= 0{,}001075\,\text{A} \end{aligned}$$
**Vastaus:** $0{,}0011\,\text{A}$ eli noin $1{,}1\,\text{mA}$. Vastauksessa on kaksi merkitsevää numeroa, koska virherajan ensimmäinen numero on 1.
**Järkevyys:** Näyttö näyttää $87{,}5\,\text{mA}$. Prosentti siitä on noin $0{,}9\,\text{mA}$ ja kaksi askelta on $0{,}2\,\text{mA}$. Yhteensä tulee noin $1{,}1\,\text{mA}$. Jos resoluutiota ei muuntaisi ampeereiksi, tulos olisi järjetön $0{,}2\,\text{A}$. Se on suurempi kuin itse virta.

## fy6-2-L2-03
**Annettu:** alueella $2\,\text{V}$ lukema $U_2 = 1{,}234\,\text{V}$ ja resoluutio $r_2 = 0{,}001\,\text{V}$. Alueella $20\,\text{V}$ lukema $U_{20} = 1{,}23\,\text{V}$ ja resoluutio $r_{20} = 0{,}01\,\text{V}$. Kummallakin virheraja on $\pm(0{,}5\,\% + 2\ \text{numeroa})$.
**Kysytty:** virherajojen suhde $\dfrac{\Delta U_{20}}{\Delta U_2}$ pelkkänä lukuna
**Periaate:** Prosenttiosa on molemmilla alueilla lähes sama, koska lukema on sama. Ero syntyy numeroiden osuudesta. Suuremmalla alueella viimeinen numero on kymmenen kertaa karkeampi.
**Kaava:** $$\begin{aligned} \Delta U &= p \cdot U + n \cdot r \\ \Delta U_{2} &= p \cdot U_{2} + n \cdot r_{2} \\ \Delta U_{20} &= p \cdot U_{20} + n \cdot r_{20} \\ \dfrac{\Delta U_{20}}{\Delta U_{2}} &= \dfrac{p \cdot U_{20} + n \cdot r_{20}}{p \cdot U_{2} + n \cdot r_{2}} \end{aligned}$$
**Muunnokset:** $p = 0{,}5\,\% = 0{,}005$. Jännitteet ovat voltteina.
**Sijoitus:** $$\begin{aligned} \Delta U_2 &= 0{,}005 \cdot 1{,}234\,\text{V} \\ &+ 2 \cdot 0{,}001\,\text{V} \\ &= 0{,}00817\,\text{V} \end{aligned}$$ ja $\Delta U_{20} = 0{,}005 \cdot 1{,}23\,\text{V} + 2 \cdot 0{,}01\,\text{V} = 0{,}02615\,\text{V}$, joten $\dfrac{\Delta U_{20}}{\Delta U_2} = \dfrac{0{,}02615\,\text{V}}{0{,}00817\,\text{V}} = 3{,}20$
**Vastaus:** $3{,}2$. Suhde lasketaan pyöristämättömistä virherajoista. Ne ovat arvioita, joten kaksi numeroa riittää. Alueen $20\,\text{V}$ virheraja on noin kolminkertainen.
**Järkevyys:** Jos virheraja olisi pelkkiä numeroita, suhde olisi $10$. Jos se olisi pelkkä prosenttiosa, suhde olisi $1$. Tulos on näiden välissä ja lähempänä pientä päätä. Syy on se, että alueella $2\,\text{V}$ prosenttiosa $0{,}006\,\text{V}$ on suurempi kuin numeroiden osuus $0{,}002\,\text{V}$.

## fy6-2-L2-04
**Annettu:** pariston jännite $9{,}0\,\text{V}$. Jännitemittari on sarjassa lampun kanssa. Mittarin resistanssi on hyvin suuri lampun resistanssiin verrattuna. Lamppu sammuu.
**Kysytty:** jännitemittarin lukema $U_\text{m}$ voltteina
**Periaate:** Jännitemittari päästää läpi vain hyvin pienen virran. Sarjaan kytkettynä se pienentää koko piirin virran lähes nollaan. Silloin lampun yli ei juuri jää jännitettä, koska lampun jännite on sen resistanssi kertaa lähes nolla oleva virta. Pariston koko jännite jää mittarin napojen välille.
**Kaava:** $$\begin{aligned} U_\text{paristo} &= U_\text{m} + U_\text{lamppu} \\ U_\text{lamppu} &= R_\text{lamppu} I \approx 0 \quad (I \approx 0) \\ U_\text{m} &= U_\text{paristo} - U_\text{lamppu} \\ U_\text{m} &\approx U_\text{paristo} \end{aligned}$$
**Muunnokset:** Muunnoksia ei tarvita, koska jännite on voltteina.
**Sijoitus:** $U_\text{m} \approx 9{,}0\,\text{V}$
**Vastaus:** noin $9{,}0\,\text{V}$. Vastauksessa on kaksi merkitsevää numeroa, kuten pariston jännitteessä.
**Järkevyys:** Simulaatiossa sarjaan kytketty jännitemittari näytti pariston jännitteen $4{,}50\,\text{V}$, ja lamppu sammui. Lukema ei voi olla suurempi kuin pariston jännite. Koska virta on lähes nolla, lukema ei ole juuri sitä pienempikään.

## fy6-2-L3-01
**Annettu:** mittarin yli jäävä jännite on $1{,}0\,\text{mV}$ jokaista milliampeeria kohti alueella $200\,\text{mA}$. Mittarin lukema on $I = 97{,}8\,\text{mA}$. Paristojen jännite on $U_0 = 4{,}5\,\text{V}$. Paristo on ihanteellinen.
**Kysytty:** mittarin yli jäävän jännitteen osuus $\dfrac{U_\text{m}}{U_0}$ prosentteina
**Periaate:** Oikean virtamittarin resistanssi ei ole nolla. Siksi mittarin yli jää pieni jännite. Käyttöohjeen mukaan jännite kasvaa samassa suhteessa kuin mittarin läpi kulkeva virta. Tämä jännite puuttuu lampulta ja vastukselta. Mittari pienentää siis piirin virtaa hieman.
**Kaava:** $$\begin{aligned} U_\text{m} &= k \cdot I \\ \dfrac{U_\text{m}}{U_0} &= \dfrac{k \cdot I}{U_0} \end{aligned}$$ missä $k = 1{,}0\,\tfrac{\text{mV}}{\text{mA}}$
**Muunnokset:** $U_0 = 4{,}5\,\text{V} = 4{,}5 \cdot 1000\,\text{mV} = 4500\,\text{mV}$
**Sijoitus:** $U_\text{m} = 1{,}0\,\tfrac{\text{mV}}{\text{mA}} \cdot 97{,}8\,\text{mA} = 97{,}8\,\text{mV}$, joten $\dfrac{U_\text{m}}{U_0} = \dfrac{97{,}8\,\text{mV}}{4500\,\text{mV}} = 0{,}0217 = 2{,}17\,\%$
**Vastaus:** $2{,}2\,\%$. Vastauksessa on kaksi merkitsevää numeroa, kuten jännitehäviössä $1{,}0\,\text{mV}$ milliampeeria kohti ja paristojen jännitteessä $4{,}5\,\text{V}$.
**Järkevyys:** Noin $100\,\text{mA}$ antaa noin $100\,\text{mV}$ eli $0{,}1\,\text{V}$. Lisäksi $0{,}1\,\text{V} : 4{,}5\,\text{V} \approx 0{,}022$. Mittari vie piiriltä muutaman prosentin jännitteestä. Se pienentää virtaa saman verran. Ilman mittaria virta olisi noin $100\,\text{mA}$. Se sopii simulaation lukemiin $97{,}8\,\text{mA}$ ja $0{,}10\,\text{A}$.

## fy6-2-L3-02
**Annettu:** mittari A: lukema $U_\text{A} = 5{,}02\,\text{V}$, virheraja $\pm(0{,}5\,\% + 2\ \text{numeroa})$. Mittari B: lukema $U_\text{B} = 5{,}14\,\text{V}$, virheraja $\pm(1{,}5\,\% + 3\ \text{numeroa})$. Molemmilla resoluutio on $r = 0{,}01\,\text{V}$. Lukemien ero on $0{,}12\,\text{V}$.
**Kysytty:** virherajojen summa $\Delta U_\text{A} + \Delta U_\text{B}$ voltteina. Lisäksi kysytään, voiko eroa pitää todisteena viasta.
**Periaate:** Valmistajan mukaan kummankin lukeman oikea arvo on oman virherajan sisällä. Lukemat sopivat yhteen, jos niiden välit menevät päällekkäin. Silloin ero on pienempi kuin virherajojen summa. Tällöin eroa ei voi osoittaa mittareiden viaksi.
**Kaava:** $$\begin{aligned} \Delta U_\text{A} &= p_\text{A} \cdot U_\text{A} + n_\text{A} \cdot r \\ \Delta U_\text{B} &= p_\text{B} \cdot U_\text{B} + n_\text{B} \cdot r \\ \Delta U_\text{A} + \Delta U_\text{B} &= p_\text{A} \cdot U_\text{A} + n_\text{A} \cdot r \\ &\quad + p_\text{B} \cdot U_\text{B} + n_\text{B} \cdot r \end{aligned}$$
**Muunnokset:** $p_\text{A} = 0{,}5\,\% = 0{,}005$ ja $p_\text{B} = 1{,}5\,\% = 0{,}015$. Jännitteet ovat voltteina.
**Sijoitus:** $\Delta U_\text{A} = 0{,}005 \cdot 5{,}02\,\text{V} + 2 \cdot 0{,}01\,\text{V} = 0{,}0451\,\text{V}$ ja $\Delta U_\text{B} = 0{,}015 \cdot 5{,}14\,\text{V} + 3 \cdot 0{,}01\,\text{V} = 0{,}1071\,\text{V}$, joten $$\begin{aligned} &\Delta U_\text{A} + \Delta U_\text{B} \\ &= 0{,}0451\,\text{V} + 0{,}1071\,\text{V} \\ &= 0{,}1522\,\text{V} \end{aligned}$$
**Vastaus:** $0{,}15\,\text{V}$. Vastauksessa on kaksi merkitsevää numeroa, koska virherajojen summan ensimmäinen numero on 1. Lukemien ero $0{,}12\,\text{V}$ on pienempi kuin $0{,}15\,\text{V}$. Välit $4{,}97$–$5{,}07\,\text{V}$ ja $5{,}03$–$5{,}25\,\text{V}$ menevät siis päällekkäin. Eron perusteella kumpaakaan mittaria ei voi sanoa vialliseksi. Se ei silti todista, että mittarit näyttäisivät aina saman.
**Järkevyys:** Halvemman mittarin virheraja on yli kaksinkertainen. Sitä sen suurempi prosentti ja numeromäärä antavat odottaa. Ero $0{,}12\,\text{V}$ on noin $2\,\%$ lukemasta. Se on samaa suuruusluokkaa kuin mittari B:n virheraja.

## fy6-2-L3-03
**Kysytty:** mitä piirissä tapahtui, miksi lamppu sammui vain hetkeksi ja näyttö jäi nollaan, ja miten lampun virta olisi pitänyt mitata
**Periaate:** Virta-alueella yleismittarin resistanssi on hyvin pieni. Silloin sarjaan kytketty mittari ei muuta piirin virtaa. Mittarin sisällä on sulake. Jos mittarin läpi kulkee liian suuri virta, sulake palaa ja katkaisee mittarin virtatien.
**Mallivastaus:** Opiskelija kytki virtamittarin lampun rinnalle, vaikka virtamittari kytketään sarjaan. Lampun napojen välille tuli rinnakkainen tie, jonka resistanssi on hyvin pieni. Lähes koko virta kulki siksi lampun ohi mittarin kautta.

Paristosta mittarin kautta takaisin paristoon johtavalla tiellä ei ollut juuri mitään, mikä olisi rajoittanut virtaa. Virta kasvoi paljon suuremmaksi kuin mittausalue $200\,\text{mA}$. Näin suurella virralla paristo ei pystynyt pitämään jännitettään. Siksi lampun jännite putosi ja lamppu sammui, kunnes mittarin sulake paloi. Palanut sulake katkaisi virran mittarin läpi. Mittari jäi siis pois piiristä.

Paristo ja lamppu muodostivat taas pelkän suljetun piirin, ja lamppu syttyi uudelleen. Näyttö jäi nollaan, koska mittarin läpi ei kulje virtaa, ennen kuin sulake vaihdetaan. Oikein mitattaessa piiri avataan esimerkiksi pariston ja lampun välistä. Virtamittari asetetaan aukkoon.

Silloin sama virta kulkee pariston, mittarin ja lampun läpi. Jos virran suuruutta ei tiedetä, aloitetaan alueelta $10\,\text{A}$. Punainen johto siirretään silloin sille kuuluvaan liittimeen.

**Itsearviointi:** Vastauksessani

- sanon, että virtamittari kytkettiin lampun rinnalle, vaikka se kuuluu kytkeä sarjaan
- selitän, että mittarin pieni resistanssi ohjasi virran lampun ohi ja niin suuri virta pudotti pariston jännitteen, minkä vuoksi lamppu sammui
- selitän, että virta kasvoi niin suureksi, että mittarin sulake paloi, minkä jälkeen mittari oli poissa piiristä, lamppu syttyi uudelleen ja näyttö jäi nollaan
- kerron, että piiri avataan ja mittari asetetaan aukkoon, jotta sama virta kulkee mittarin ja lampun läpi.

## fy6-2-L1-06
**Kysytty:** miten virtamittari kytketään lampun läpi kulkevan virran mittaamiseksi.
**Periaate:** Virta on varauksen kulkua johtimen poikkileikkauksen läpi. Siksi koko mitattavan virran täytyy kulkea virtamittarin läpi. Virtamittari kytketään sarjaan: piiri avataan ja mittari asetetaan aukkoon. Virtamittarin resistanssi on hyvin pieni. Rinnalle kytkettynä se ohjaisi virran komponentin ohi ja tekisi oikosulun.
**Mallivastaus:** Piiri avataan esimerkiksi pariston ja lampun välistä, ja virtamittari asetetaan aukkoon. Silloin sama virta kulkee pariston, mittarin ja lampun läpi. Mittari näyttää lampun virran. Mittaria ei liitetä lampun napojen väliin, koska niin kytketään jännitemittari. Virtamittarin pieni resistanssi aiheuttaisi oikosulun.

Mittaria ei myöskään liitetä pariston napojen väliin. Sitä ei jätetä ilman johtoja lampun viereen, sillä mittari mittaa vain oman johtimensa läpi kulkevan virran.

## fy6-2-L1-07
**Kysytty:** miksi jännitemittarin resistanssin pitää olla hyvin suuri.
**Periaate:** Jännitemittari kytketään rinnalle, joten osa piirin virrasta kulkee mittarin kautta. Mitä suurempi mittarin resistanssi on, sitä pienempi virta mittarin läpi kulkee. Virta, joka menee pois komponentilta, muuttaisi juuri sitä jännitettä, jota yritetään mitata.
**Mallivastaus:** Kun jännitemittarin resistanssi on hyvin suuri, mittarin läpi kulkee vain hyvin pieni virta. Silloin mittari ei vie virtaa mitattavalta komponentilta eikä muuta piiriä. Lukema on lähellä jännitettä, joka komponentilla oli ennen mittaria. Suuri resistanssi ei vahvista jännitettä. Se ei kasvata mittarin läpi kulkevaa virtaa, eikä se liity johtojen kuumenemiseen. Samasta syystä virtamittarin resistanssin pitää olla päinvastoin hyvin pieni.

## fy6-2-L1-08
**Annettu:** lukema $U = 5{,}98\,\text{V}$ alueella $20\,\text{V}$, resoluutio $r = 0{,}01\,\text{V}$, virheraja $\pm(0{,}5\,\% + 2\ \text{numeroa})$
**Kysytty:** virheraja $\Delta U$ voltteina ja mittaustulos muodossa $U \pm \Delta U$
**Periaate:** Virheraja on prosenttiosuus lukemasta ja siihen lisätty kaksi viimeisen numeron askelta. Mittaustulos ilmoitetaan lukemana ja virherajana. Virheraja pyöristetään yhteen merkitsevään numeroon.
**Kaava:** $\Delta U = p \cdot U + n \cdot r$
**Muunnokset:** $p = 0{,}5\,\% = 0{,}005$. Lukema ja resoluutio ovat jo voltteina.
**Sijoitus:** $\Delta U = 0{,}005 \cdot 5{,}98\,\text{V} + 2 \cdot 0{,}01\,\text{V} = 0{,}0299\,\text{V} + 0{,}02\,\text{V} = 0{,}0499\,\text{V}$
**Vastaus:** $\Delta U = 0{,}05\,\text{V}$. Vastauksessa on yksi merkitsevä numero, koska ensimmäinen numero on 4. Laskimen arvo on $0{,}0499\,\text{V}$. Mittaustulos on $U = 5{,}98\,\text{V} \pm 0{,}05\,\text{V}$ eli väli $5{,}93$–$6{,}03\,\text{V}$. Lukema kirjoitetaan samalla desimaalien määrällä kuin virheraja.
**Järkevyys:** Virheraja $0{,}05\,\text{V}$ on alle prosentti lukemasta $5{,}98\,\text{V}$. Lukema on noin kolmasosa alueesta $20\,\text{V}$ ($5{,}98 : 20 = 0{,}30$). Prosenttiosa $0{,}03\,\text{V}$ ja numeroiden osuus $0{,}02\,\text{V}$ ovat samaa suuruusluokkaa. Molemmat siis vaikuttavat.

## fy6-2-L2-05
**Annettu:** esimerkkiaineisto: alueella $2\,\text{V}$ lukema $1{,}847\,\text{V}$ ja resoluutio $0{,}001\,\text{V}$, alueella $20\,\text{V}$ lukema $1{,}85\,\text{V}$ ja resoluutio $0{,}01\,\text{V}$, alueella $200\,\text{V}$ lukema $1{,}8\,\text{V}$ ja resoluutio $0{,}1\,\text{V}$. Virheraja kaikilla alueilla on $\pm(0{,}5\,\% + 2\ \text{numeroa})$.
**Kysytty:** a) virheraja jokaisella alueella, b) paras alue ja perustelu. Vastauslaatikkoon parhaan alueen virheraja millivoltteina.
**Periaate:** Valmistajan virheraja on osuus lukemasta ja siihen lisätty kaksi viimeisen numeron askelta. Lukema on kaikilla alueilla likimain sama. Siksi prosenttiosa on likimain sama, ja ero syntyy numeroiden osuudesta. Mitä pienempi alue on, sitä pienempi on resoluutio ja sitä pienempi on virheraja.
**Kaava:** $\Delta U = p \cdot U + n \cdot r$
**Muunnokset:** $p = 0{,}5\,\% = 0{,}005$. Lukemat ja resoluutiot ovat voltteina. Lopuksi tulos muutetaan millivolteiksi: $1\,\text{V} = 1000\,\text{mV}$.
**Sijoitus:**
$$\begin{aligned} \Delta U_2 &= 0{,}005 \cdot 1{,}847\,\text{V} \\ &+ 2 \cdot 0{,}001\,\text{V} \\ &= 0{,}009235\,\text{V} + 0{,}002\,\text{V} \\ &= 0{,}011235\,\text{V} \\ &= 11{,}235\,\text{mV} \end{aligned}$$
$\Delta U_{20} = 0{,}005 \cdot 1{,}85\,\text{V} + 2 \cdot 0{,}01\,\text{V} = 0{,}00925\,\text{V} + 0{,}02\,\text{V} = 0{,}02925\,\text{V} = 29{,}25\,\text{mV}$
$\Delta U_{200} = 0{,}005 \cdot 1{,}8\,\text{V} + 2 \cdot 0{,}1\,\text{V} = 0{,}009\,\text{V} + 0{,}2\,\text{V} = 0{,}209\,\text{V} = 209\,\text{mV}$
**Vastaus:** paras alue on $2\,\text{V}$, koska sen virheraja on pienin: $11\,\text{mV}$. Vastauksessa on kaksi merkitsevää numeroa, koska ensimmäinen numero on 1. Laskimen arvo on $11{,}235\,\text{mV}$. Alueen $20\,\text{V}$ virheraja on $30\,\text{mV}$ ja alueen $200\,\text{V}$ virheraja $0{,}2\,\text{V}$. Laskimen arvot ovat $29{,}25\,\text{mV}$ ja $209\,\text{mV}$. Jännite mahtuu alueelle $2\,\text{V}$. Pienin sopiva alue antaa siis tarkimman tuloksen.
**Järkevyys:** Prosenttiosa on kaikilla alueilla noin $9\,\text{mV}$. Numeroiden osuudet ovat $2\,\text{mV}$, $20\,\text{mV}$ ja $200\,\text{mV}$. Alueella $200\,\text{V}$ virheraja $209\,\text{mV}$ on yli $11$ prosenttia lukemasta $1{,}8\,\text{V}$. Alueella $2\,\text{V}$ se on noin $0{,}6\,\%$.

## fy6-2-L2-06
**Kysytty:** mitä tehdään, kun virta-alueella $200\,\text{mA}$ mittarin näytössä lukee OL.
**Periaate:** OL tarkoittaa, että mitattava arvo on yli valitun mittausalueen. Se ei ole vikailmoitus, eikä se tarkoita nollaa. Kun suuruusluokkaa ei tiedetä, mittaus aloitetaan suurimmalta alueelta. Sitten siirrytään pienimmälle alueelle, jolle lukema mahtuu.
**Mallivastaus:** Lampun virta on suurempi kuin $200\,\text{mA}$. Siksi valitaan suurempi virta-alue ja katkaistaan virta tai avataan piiri. Vasta sitten punainen johto siirretään suurille virroille tarkoitettuun liittimeen. Kun lukema saadaan, alue voidaan vaihtaa pienimmäksi alueeksi, jolle lukema mahtuu. Silloin virheraja pienenee.

Pienemmälle alueelle siirtyminen ei auttaisi, koska virta ylittää jo nykyisen alueen. Mittari ei ole rikki, koska OL on tavallinen ilmoitus alueen ylityksestä. Virta ei ole nolla, koska nolla näkyisi lukemana nolla.

## fy6-2-L2-07
**Annettu:** esimerkkiaineisto: lukemat $12{,}48\,\text{V}$, $12{,}52\,\text{V}$, $12{,}46\,\text{V}$, $12{,}50\,\text{V}$ ja $12{,}49\,\text{V}$ alueella $20\,\text{V}$, resoluutio $r = 0{,}01\,\text{V}$, virheraja $\pm(0{,}5\,\% + 2\ \text{numeroa})$, täyteen ladatun akun lepojännite $12{,}60\,\text{V}$
**Kysytty:** a) keskiarvo, b) hajonnan arvio puoleksi vaihteluvälistä, c) mittarin virheraja keskiarvolle, d) sopusointu lepojännitteen kanssa. Vastauslaatikkoon c)-kohdan virheraja voltteina.
**Periaate:** Toistomittaus kertoo, kuinka paljon lukemat hajoavat. Puolet vaihteluvälistä on yksinkertainen arvio hajonnasta. Se ei ole keskiarvon epävarmuus. Mittarin virheraja ei pienene toistamalla, koska se kuuluu mittariin. Tulos on sopusoinnussa vertailuarvon kanssa, jos arvojen ero on pienempi kuin virheraja.
**Kaava:** $$\begin{aligned} U_\text{ka} &= \dfrac{\text{lukemien summa}}{N} \\ s &= \dfrac{U_\text{max} - U_\text{min}}{2} \\ \Delta U &= p \cdot U_\text{ka} + n \cdot r \end{aligned}$$
**Muunnokset:** $p = 0{,}5\,\% = 0{,}005$. Kaikki jännitteet ovat voltteina.
**Sijoitus:** a) Lukemien summa on $62{,}45\,\text{V}$ ja lukemia on $N = 5$, joten $U_\text{ka} = 62{,}45\,\text{V} : 5 = 12{,}49\,\text{V}$. b) Hajonnan arvio on $$(12{,}52\,\text{V} - 12{,}46\,\text{V}) : 2 = 0{,}03\,\text{V}$$. c) $\Delta U = 0{,}005 \cdot 12{,}49\,\text{V} + 2 \cdot 0{,}01\,\text{V} = 0{,}06245\,\text{V} + 0{,}02\,\text{V} = 0{,}08245\,\text{V}$
**Vastaus:** c)-kohdan virheraja on $0{,}08\,\text{V}$. Vastauksessa on yksi merkitsevä numero, koska ensimmäinen numero on 8. Laskimen arvo on $0{,}08245\,\text{V}$. Keskiarvo on $12{,}49\,\text{V}$ ja hajonnan arvio $0{,}03\,\text{V}$. Lepojännitteen ja keskiarvon ero on $12{,}60\,\text{V} - 12{,}49\,\text{V} = 0{,}11\,\text{V}$. Se on suurempi kuin virheraja $0{,}08\,\text{V}$.

Tulos $12{,}49\,\text{V} \pm 0{,}08\,\text{V}$ ei ole sopusoinnussa täyteen ladatun akun lepojännitteen kanssa. Akku on todennäköisesti osittain purkautunut. Toistaminen ei auttaisi, koska hajonta $0{,}03\,\text{V}$ on jo pieni ja virheraja kuuluu mittariin.
**Järkevyys:** Tulosväli $12{,}41$–$12{,}57\,\text{V}$ ei sisällä arvoa $12{,}60\,\text{V}$. Väli on kuitenkin lähellä sitä, joten akku on vain vähän vajaa. Virheraja $0{,}08\,\text{V}$ on lähes kolminkertainen hajonnan arvioon $0{,}03\,\text{V}$ nähden. Mittarin oma virheraja hallitsee siis tulosta, eikä lukemien toistaminen pienennä sitä.

## fy6-2-L3-04
**Annettu:** esimerkkitilanne: jännitelähde $U_0 = 12{,}0\,\text{V}$ (ihanteellinen), vastukset $R_1 = R_2 = 1{,}0\,\text{M}\Omega$ peräkkäin, mittarin resistanssi $R_\text{m} = 10\,\text{M}\Omega$ vastuksen $R_2$ rinnalla. Mittarin alueen $20\,\text{V}$ virheraja on $\pm(0{,}5\,\% + 2\ \text{numeroa})$ ja resoluutio $0{,}01\,\text{V}$.
**Kysytty:** a) $R_2$:n jännite ilman mittaria, b) mittarin näyttämä jännite $U$, c) mittarin aiheuttama jännitteen pieneneminen prosentteina (vastauslaatikkoon), d) vertailu virherajaan ja luotettavampi mittaus
**Periaate:** Mittari on vastuksen $R_2$ rinnalla, joten niillä on sama jännite $U$. Mittarin läpi kulkeva virta on pois piirin muusta virrasta. Vastuksen $R_1$ läpi kulkeva virta on vastuksen $R_2$ ja mittarin virtojen summa. Jännitteet ovat samassa silmukassa: $U_1 + U = U_0$. Virta saadaan vastuksen jännitteestä ja resistanssista: $I = U : R$.
**Kaava:** $$\begin{aligned} U_0 &= U_1 + U \\ U_1 &= R_1 I_1 \\ I_1 &= I_2 + I_\text{m} \\ I_2 &= \dfrac{U}{R_2} \\ I_\text{m} &= \dfrac{U}{R_\text{m}} \\ \dfrac{U_0 - U}{R_1} &= \dfrac{U}{R_2} + \dfrac{U}{R_\text{m}} \\ U_0 - U &= U \cdot \dfrac{R_1}{R_2} + U \cdot \dfrac{R_1}{R_\text{m}} \\ U_0 &= U \left(1 + \dfrac{R_1}{R_2} + \dfrac{R_1}{R_\text{m}}\right) \\ U &= \dfrac{U_0}{1 + \dfrac{R_1}{R_2} + \dfrac{R_1}{R_\text{m}}} \\ s &= \dfrac{U_\text{ilman} - U}{U_\text{ilman}} \end{aligned}$$
**Muunnokset:** Vastusten suhteet ovat paljaita lukuja, joten megaohmeja ei tarvitse muuntaa: $\dfrac{R_1}{R_2} = 1{,}0$ ja $\dfrac{R_1}{R_\text{m}} = \dfrac{1{,}0\,\text{M}\Omega}{10\,\text{M}\Omega} = 0{,}10$.
**Sijoitus:** a) Ilman mittaria vastuksilla on sama virta ja sama resistanssi, joten jännite jakautuu tasan: $U_\text{ilman} = 12{,}0\,\text{V} : 2 = 6{,}00\,\text{V}$. b) Silloin $U = \dfrac{12{,}0\,\text{V}}{1 + 1{,}0 + 0{,}10} = \dfrac{12{,}0\,\text{V}}{2{,}10} = 5{,}714\,\text{V}$. c) Pieneneminen on $6{,}00\,\text{V} - 5{,}714\,\text{V} = 0{,}286\,\text{V}$, joten $\dfrac{0{,}286\,\text{V}}{6{,}00\,\text{V}} = 0{,}0476 = 4{,}76\,\%$. d) Lukemalle $5{,}71\,\text{V}$ mittarin virheraja on $\Delta U = 0{,}005 \cdot 5{,}71\,\text{V} + 2 \cdot 0{,}01\,\text{V} = 0{,}0486\,\text{V}$.
**Vastaus:** c)-kohdan tulos on $4{,}8\,\%$. Vastauksessa on kaksi merkitsevää numeroa, kuten annetuissa resistansseissa. Laskimen arvo on $4{,}76\,\%$. Ilman mittaria jännite on $6{,}00\,\text{V}$ ja mittarin näyttämä jännite $5{,}71\,\text{V}$. Mittarin aiheuttama muutos $0{,}286\,\text{V}$ on noin $5{,}9$-kertainen virherajaan $0{,}0486\,\text{V}$ verrattuna. Virheraja kertoo vain mittarin sisäisen epätarkkuuden.

Se ei kerro mittarin vaikutusta piiriin. Mittaustulos $5{,}71\,\text{V} \pm 0{,}05\,\text{V}$ ei siis ole luotettava, koska jännite ilman mittaria, $6{,}00\,\text{V}$, jää sen ulkopuolelle. Mittaus on luotettavampi, kun mittarin resistanssi on paljon suurempi kuin mitattavan komponentin resistanssi tai kun vastukset ovat pienempiä.

Jos vastukset olisivat $R_1 = R_2 = 10\,\text{k}\Omega$, mittarin vaikutus olisi vain $0{,}05\,\%$.
**Järkevyys:** Tarkistetaan sijoittamalla takaisin. Vastuksen $R_1$ läpi kulkee virta $$\begin{aligned} &(12{,}0 - 5{,}714)\,\text{V} : 1{,}0\,\text{M}\Omega \\ &= 6{,}29\,\mu\text{A} \end{aligned}$$. Se on vastuksen $R_2$ virran ja mittarin virran summa: $$\begin{aligned} &5{,}714\,\mu\text{A} + 0{,}571\,\mu\text{A} \\ &= 6{,}29\,\mu\text{A} \end{aligned}$$. Mittari vie vastuksen $R_2$ virrasta lähes kymmenesosan. Jännite pienenee siksi noin $5\,\%$, mikä sopii tulokseen $4{,}8\,\%$. Pienempien vastusten tapauksessa $U = 12{,}0\,\text{V} : 2{,}001 = 5{,}997\,\text{V}$. Se on lähes $6{,}00\,\text{V}$.

## fy6-2-L3-05
**Annettu:** esimerkkiaineisto: jännitemittarin resistanssi $10\,\text{M}\Omega$, jännite $U = 4{,}52\,\text{V}$ alueella $20\,\text{V}$ ($r = 0{,}01\,\text{V}$, virheraja $\pm(0{,}5\,\% + 2\ \text{numeroa})$), virta $I = 38{,}4\,\text{mA}$ alueella $200\,\text{mA}$ ($r = 0{,}1\,\text{mA}$, virheraja $\pm(1{,}0\,\% + 2\ \text{numeroa})$). Opiskelijan väite: $R = 117{,}71\,\Omega$, joten vastus ei ole $120\,\Omega$ vaan viallinen.
**Kysytty:** a) $R = U : I$, b) suhteelliset virherajat, c) resistanssin virheraja $\Delta R$ ohmeina (vastauslaatikkoon), d) päätelmän arviointi ja oikea tulos
**Periaate:** Resistanssi lasketaan mittaustuloksista osamääränä $R = U : I$. Sen virheraja saadaan osamäärän säännöstä: suhteellinen virheraja on jännitteen ja virran suhteellisten virherajojen summa. Tulos on sopusoinnussa nimellisarvon kanssa, jos nimellisarvo mahtuu tulosväliin. Pelkkä ero lasketusta arvosta ei osoita vikaa.
**Kaava:** $$\begin{aligned} R &= \dfrac{U}{I} \\ \Delta U &= p_U \cdot U + n_U \cdot r_U \\ \Delta I &= p_I \cdot I + n_I \cdot r_I \\ \dfrac{\Delta R}{R} &= \dfrac{\Delta U}{U} + \dfrac{\Delta I}{I} \\ \Delta R &= \dfrac{\Delta R}{R} \cdot R \end{aligned}$$
**Muunnokset:** $p_U = 0{,}5\,\% = 0{,}005$ ja $p_I = 1{,}0\,\% = 0{,}010$. Virta muutetaan ampeereiksi: $I = 38{,}4\,\text{mA} = 0{,}0384\,\text{A}$.
**Sijoitus:** a) $R = \dfrac{4{,}52\,\text{V}}{0{,}0384\,\text{A}} = 117{,}71\,\Omega$. b) $\Delta U = 0{,}005 \cdot 4{,}52\,\text{V} + 2 \cdot 0{,}01\,\text{V} = 0{,}0426\,\text{V}$, joten $\dfrac{\Delta U}{U} = \dfrac{0{,}0426\,\text{V}}{4{,}52\,\text{V}} = 0{,}00942 = 0{,}94\,\%$. Lisäksi $\Delta I = 0{,}010 \cdot 38{,}4\,\text{mA} + 2 \cdot 0{,}1\,\text{mA} = 0{,}584\,\text{mA}$, joten $\dfrac{\Delta I}{I} = \dfrac{0{,}584\,\text{mA}}{38{,}4\,\text{mA}} = 0{,}0152 = 1{,}5\,\%$. c) Suhteellinen virheraja on $$\begin{aligned} &0{,}00942 + 0{,}0152 \\ &= 0{,}0246 \\ &= 2{,}5\,\% \end{aligned}$$, joten $\Delta R = 0{,}0246 \cdot 117{,}71\,\Omega = 2{,}90\,\Omega$.
**Vastaus:** c)-kohdan virheraja on $\Delta R = 3\,\Omega$. Vastauksessa on yksi merkitsevä numero. Laskimen arvo on $2{,}90\,\Omega$. Mittaustulos on $R = 118\,\Omega \pm 3\,\Omega$ eli väli $115$–$121\,\Omega$. Nimellisarvo $120\,\Omega$ mahtuu tähän väliin. Opiskelijan päätelmä on väärä. Ero nimellisarvoon on $2{,}3\,\Omega$, ja se on pienempi kuin virheraja.

Mittaus ei siis osoita vastusta vialliseksi. Raportissa pitää antaa tulos virherajoineen ja pyöristää tulos virherajan mukaan. Viittä merkitsevää numeroa ei kirjoiteta ilman virherajaa. Jännitemittarin virta on $4{,}52\,\text{V} : 10\,\text{M}\Omega = 0{,}45\,\mu\text{A}$. Se on vain $0{,}001\,\%$ virrasta $38{,}4\,\text{mA}$, joten sen voi jättää huomiotta.

Mittarin resistanssi on suuri verrattuna vastukseen $118\,\Omega$.
**Järkevyys:** Jännitteen ja virran suhteelliset virherajat ovat noin yksi ja puolitoista prosenttia. Niiden summa on noin kaksi ja puoli prosenttia. Luvusta $118\,\Omega$ $2{,}5\,\%$ on noin $3\,\Omega$. Nimellisarvo $120\,\Omega$ poikkeaa mittaustuloksesta noin $2\,\%$ ($2{,}29\,\Omega : 117{,}71\,\Omega = 1{,}95\,\%$). Se on pienempi kuin $2{,}5\,\%$.

## fy6-2-L2-08
**Kysytty:** mikä opiskelijan mittaussuunnitelman riveistä on väärin, kun lampun virta ja jännite mitataan yleismittareilla.
**Periaate:** Virtamittari kytketään sarjaan ja jännitemittari rinnalle. Tuntemattoman arvon mittaus aloitetaan suurimmalta alueelta. Lopullinen lukema luetaan kuitenkin pienimmältä alueelta, jolle arvo mahtuu. Lukeman virheraja on $\Delta x = p \cdot x + n \cdot r$, ja pienellä alueella resoluutio $r$ on pienempi.
**Mallivastaus:** Rivi 1 on oikein: virran on kuljettava mittarin läpi, joten mittari on sarjassa lampun kanssa.

Rivi 2 on oikein: suuruusluokkaa ei tiedetä, joten aloitetaan alueelta $10\,\text{A}$. Silloin sulake ei pala.

Rivi 3 on väärin. Lukema $0{,}14\,\text{A} = 140\,\text{mA}$ mahtuu alueelle $200\,\text{mA}$. Virherajat ovat alueella $10\,\text{A}$

$$\Delta I = 0{,}020 \cdot 0{,}14\,\text{A} + 3 \cdot 0{,}01\,\text{A}$$

$\Delta I \approx 0{,}033\,\text{A} = 33\,\text{mA}$ (välitulos, noin $0{,}03\,\text{A}$)

ja alueella $200\,\text{mA}$, kun lukema on noin $140{,}0\,\text{mA}$ ja $2 \cdot 0{,}1\,\text{mA} = 0{,}2\,\text{mA}$,

$$\Delta I = 0{,}010 \cdot 140\,\text{mA} + 0{,}2\,\text{mA}$$

$\Delta I = 1{,}6\,\text{mA}$

Suurella alueella virheraja on siis noin kaksikymmenkertainen. Lopullinen virta luetaan alueelta $200\,\text{mA}$.

Rivi 4 on oikein: jännitemittari on lampun rinnalla. Alueella $2\,\text{V}$ näyttö näyttää enintään $1{,}999\,\text{V}$, joten $4{,}38\,\text{V}$ antaisi OL. Pienin alue, jolle lukema mahtuu, on $20\,\text{V}$.

Oikea vastaus on rivi 3.

## fy6-2-L2-09
**Annettu:** kuva: näytön lukema $U = 1{,}37\,\text{V}$ ja valitsin alueella $20\,\text{V}$; virheraja $\pm(0{,}5\,\% + 2\ \text{numeroa})$
**Kysytty:** lukeman virheraja $\Delta U$ voltteina
**Periaate:** Mittarin virheraja on osuus lukemasta ja lisäksi kaksi viimeisen numeron askelta. Lukema ja alue luetaan kuvasta, koska resoluutio riippuu alueesta.
**Kuvaajan lukeminen:** Näytössä on $1{,}37\,\text{V}$, eli lukema on $U = 1{,}37\,\text{V}$. Valitsimen osoitin on alueella $20\,\text{V}$. Näytössä on kaksi desimaalia, joten viimeisen numeron askel eli resoluutio on $r = 0{,}01\,\text{V}$.
**Kaava:** $\Delta U = p \cdot U + n \cdot r$
**Muunnokset:** $p = 0{,}5\,\% = 0{,}005$. Kaikki jännitteet ovat voltteina.
**Sijoitus:** $\Delta U = 0{,}005 \cdot 1{,}37\,\text{V} + 2 \cdot 0{,}01\,\text{V} = 0{,}00685\,\text{V} + 0{,}02\,\text{V} = 0{,}02685\,\text{V}$
**Vastaus:** $\Delta U \approx 0{,}03\,\text{V}$, joten $U = 1{,}37\,\text{V} \pm 0{,}03\,\text{V}$. Virheraja pyöristetään yhteen merkitsevään numeroon.
**Järkevyys:** Numeroiden osuus $0{,}02\,\text{V}$ on suurin osa virherajasta, koska lukema on pieni alueeseen $20\,\text{V}$ verrattuna. Virheraja on noin $2\,\%$ lukemasta, ja sama tulos saadaan laskulla $0{,}03\,\text{V} : 1{,}37\,\text{V} = 0{,}02$.

## fy6-2-L2-10
**Annettu:** kuva: lukema $U = 1{,}37\,\text{V}$ alueella $20\,\text{V}$; valmistajan arvo $U_0 = 1{,}45\,\text{V}$; virheraja $\pm(0{,}5\,\% + 2\ \text{numeroa})$
**Kysytty:** suhde $\dfrac{U_0 - U}{\Delta U}$ puhtaana lukuna ja johtopäätös
**Periaate:** Lukema sopii yhteen nimellisarvon kanssa, jos arvojen ero on enintään lukeman virheraja. Siksi eroa verrataan virherajaan.
**Kuvaajan lukeminen:** Näytön lukema on $U = 1{,}37\,\text{V}$ ja valitsin on alueella $20\,\text{V}$. Näytössä on kaksi desimaalia, joten resoluutio on $r = 0{,}01\,\text{V}$.
**Kaava:** $$\begin{aligned} \Delta U &= p \cdot U + n \cdot r \\ q &= \dfrac{U_0 - U}{\Delta U} \end{aligned}$$
**Muunnokset:** $p = 0{,}5\,\% = 0{,}005$. Kaikki jännitteet ovat voltteina.
**Sijoitus:** $\Delta U = 0{,}005 \cdot 1{,}37\,\text{V} + 2 \cdot 0{,}01\,\text{V} = 0{,}02685\,\text{V}$ ja ero on $U_0 - U = 1{,}45\,\text{V} - 1{,}37\,\text{V} = 0{,}08\,\text{V}$, joten $\dfrac{0{,}08\,\text{V}}{0{,}02685\,\text{V}} = 2{,}98$
**Vastaus:** noin $3{,}0$ kertaa. Ero on kolminkertainen virherajaan verrattuna eli suurempi kuin virheraja, joten lukema ei sovi yhteen valmistajan arvon kanssa. Mittarin virheraja ei selitä eroa.
**Järkevyys:** Lukeman virheraja antaa välin $1{,}34\,\text{V}$–$1{,}40\,\text{V}$, ja $1{,}45\,\text{V}$ on sen ulkopuolella. Se sopii suhteeseen $3{,}0 > 1$. Syy voi olla esimerkiksi se, että lamppua käytetään eri jännitteellä kuin nimellisarvo. Mittari ei ole syy.
