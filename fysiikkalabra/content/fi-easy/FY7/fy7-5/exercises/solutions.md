## fy7-5-L1-01
**Annettu:** neliön sivu $a = 0{,}12\,\text{m}$, magneettivuon tiheys $B = 0{,}35\,\text{T}$, kenttä kohtisuorassa silmukan tasoa vastaan
**Kysytty:** silmukan läpi kulkeva magneettivuo $\Phi$ milliwebereinä
**Periaate:** Kenttä on homogeeninen ja kohtisuorassa silmukan tasoa vastaan. Silloin magneettivuo on kentän ja pinta-alan tulo. Silmukka on neliö, joten sen pinta-ala on sivun neliö.
**Kaava:** $\Phi = BA$ ja $A = a^2$, joten $\Phi = B a^2$
**Muunnokset:** Lähtöarvot ovat SI-yksiköissä. Vastaus muunnetaan milliwebereiksi: $1\,\text{Wb} = 1000\,\text{mWb}$.
**Sijoitus:** $\Phi = 0{,}35\,\text{T} \cdot (0{,}12\,\text{m})^2 = 0{,}35\,\text{T} \cdot 0{,}0144\,\text{m}^2 = 0{,}00504\,\text{Wb} = 5{,}04\,\text{mWb}$
**Vastaus:** $5{,}0\,\text{mWb}$. Vastauksessa on kaksi merkitsevää numeroa, koska lähtöarvoissakin on kaksi.
**Järkevyys:** Silmukan pinta-ala on vähän alle $0{,}015\,\text{m}^2$. Se on noin A6-arkin (postikortin) kokoinen. Kenttä on kymmenesosien teslojen luokkaa, joten vuo on tuhannesosien webereiden luokkaa. Jos sivu olisi kaksinkertainen, vuo olisi nelinkertainen.

## fy7-5-L1-02
**Annettu:** kierrosten lukumäärä $N = 400$, yhden kierroksen vuon muutos $\Delta\Phi = 1{,}5\,\text{mWb}$, aika $\Delta t = 0{,}20\,\text{s}$
**Kysytty:** käämiin syntyvän induktiojännitteen suuruus $|e|$ voltteina
**Periaate:** Kun magneetti työnnetään käämiin, käämin läpi kulkeva magneettivuo muuttuu. Siksi käämiin syntyy induktiojännite induktiolain mukaan. Vuo kasvaa tasaisesti, joten jännite on koko ajan vakio. Kierrokset ovat sarjassa, joten jännite on $N$-kertainen yhden kierroksen jännitteeseen verrattuna.
**Kaava:** $|e| = N\dfrac{\Delta\Phi}{\Delta t}$
**Muunnokset:** $\Delta\Phi = 1{,}5\,\text{mWb} = 1{,}5 \cdot 10^{-3}\,\text{Wb}$
**Sijoitus:** $|e| = 400 \cdot \dfrac{1{,}5 \cdot 10^{-3}\,\text{Wb}}{0{,}20\,\text{s}} = 400 \cdot 7{,}5 \cdot 10^{-3}\,\text{V} = 3{,}0\,\text{V}$
**Vastaus:** $3{,}0\,\text{V}$. Vastauksessa on kaksi merkitsevää numeroa, koska vuon muutoksessa ja ajassa on kaksi.
**Järkevyys:** Yksiköt sopivat: $\tfrac{\text{Wb}}{\text{s}} = \text{V}$. Yksi kierros antaisi vain $7{,}5\,\text{mV}$. Satojen kierrosten käämillä jännite nousee voltteihin. Se vastaa koulun käämeillä tehtyjä kokeita.

## fy7-5-L1-03
**Annettu:** tangon pituus $l = 0{,}25\,\text{m}$, vauhti $v = 2{,}0\,\text{m/s}$, magneettivuon tiheys $B = 0{,}40\,\text{T}$. Tanko, nopeus ja kenttä ovat keskenään kohtisuorassa.
**Kysytty:** tangon päiden välinen induktiojännite $e$ voltteina
**Periaate:** Tangon mukana liikkuviin elektroneihin kohdistuu magneettinen voima $|q|vB$ tangon suuntaan. Siksi elektroneja kertyy tangon toiseen päähän. Siirtyminen loppuu, kun syntyvä sähkökenttä $E = vB$ kumoaa magneettisen voiman. Päiden välinen jännite on $El$.
**Kaava:** $$\begin{aligned} F_\text{m} &= |q|vB \\ F_\text{s} &= |q|E \\ F_\text{s} &= F_\text{m} \Rightarrow E = vB \\ e &= El \\ e &= vBl \end{aligned}$$
**Muunnokset:** Ei tarvita. Kaikki suureet ovat SI-yksiköissä, ja $\tfrac{\text{m}}{\text{s}} \cdot \text{T} \cdot \text{m} = \text{V}$.
**Sijoitus:** $e = 2{,}0\,\text{m/s} \cdot 0{,}40\,\text{T} \cdot 0{,}25\,\text{m} = 0{,}20\,\text{V}$
**Vastaus:** $0{,}20\,\text{V}$. Vastauksessa on kaksi merkitsevää numeroa, koska lähtöarvoissakin on kaksi.
**Järkevyys:** Tanko pyyhkäisee joka sekunti pinta-alan $0{,}25\,\text{m} \cdot 2{,}0\,\text{m} = 0{,}50\,\text{m}^2$. Vuo kasvaa siis nopeudella $0{,}40\,\text{T} \cdot 0{,}50\,\tfrac{\text{m}^2}{\text{s}} = 0{,}20\,\tfrac{\text{Wb}}{\text{s}}$. Induktiolaki antaa saman jännitteen.

## fy7-5-L1-04
**Annettu:** kierrosten lukumäärä $N = 150$, keskimääräinen induktiojännite $|e| = 0{,}45\,\text{V}$, aika $\Delta t = 0{,}12\,\text{s}$
**Kysytty:** yhden kierroksen läpi kulkevan magneettivuon muutos $\Delta\Phi$ milliwebereinä
**Periaate:** Jännite syntyy, koska vuo pienenee, kun magneetti vedetään pois. Induktiolain mukaan keskimääräinen jännite on vuon muutos jaettuna ajalla ja kerrottuna kierrosten lukumäärällä. Jännite, aika ja kierrokset tunnetaan, joten vuon muutoksen voi ratkaista.
**Kaava:** $$\begin{aligned} |e| &= N\dfrac{\Delta\Phi}{\Delta t} \\ \Delta\Phi &= \dfrac{|e|\,\Delta t}{N} \end{aligned}$$
**Muunnokset:** Lähtöarvot ovat SI-yksiköissä, ja $\text{V}\cdot\text{s} = \text{Wb}$. Vastaus muunnetaan milliwebereiksi: $1\,\text{Wb} = 1000\,\text{mWb}$.
**Sijoitus:** $\Delta\Phi = \dfrac{0{,}45\,\text{V} \cdot 0{,}12\,\text{s}}{150} = \dfrac{0{,}054\,\text{V}\cdot\text{s}}{150} = 3{,}6 \cdot 10^{-4}\,\text{Wb} = 0{,}36\,\text{mWb}$
**Vastaus:** $0{,}36\,\text{mWb}$. Vastauksessa on kaksi merkitsevää numeroa, koska jännitteessä ja ajassa on kaksi.
**Järkevyys:** Tarkistus: $$\begin{aligned} &150 \cdot 3{,}6 \cdot 10^{-4}\,\text{Wb} : 0{,}12\,\text{s} \\ &= 0{,}45\,\text{V} \end{aligned}$$. Oletetaan, että käämin pinta-ala on noin $10\,\text{cm}^2$. Silloin vuo vastaa noin $0{,}4\,\text{T}$:n kenttää käämin sisällä. Se sopii voimakkaalle kestomagneetille.

## fy7-5-L1-05
**Annettu:** induktiojännite $e = 12\,\text{mV}$, tangon kentässä oleva pituus $l = 0{,}30\,\text{m}$, magneettivuon tiheys $B = 0{,}080\,\text{T}$. Nopeus on kohtisuorassa tankoa ja kenttää vastaan.
**Kysytty:** tangon vauhti $v$ metreinä sekunnissa
**Periaate:** Liikkuvan tangon elektroneihin kohdistuva magneettinen voima siirtää niitä tangon päähän. Päiden välille syntyy jännite $e = vBl$. Jännite on verrannollinen vauhtiin, joten mitatusta jännitteestä voi ratkaista vauhdin.
**Kaava:** $$\begin{aligned} e &= vBl \\ v &= \dfrac{e}{Bl} \end{aligned}$$
**Muunnokset:** $e = 12\,\text{mV} = 12 \cdot 0{,}001\,\text{V} = 0{,}012\,\text{V}$
**Sijoitus:** $v = \dfrac{0{,}012\,\text{V}}{0{,}080\,\text{T} \cdot 0{,}30\,\text{m}} = \dfrac{0{,}012\,\text{V}}{0{,}024\,\text{T}\cdot\text{m}} = 0{,}50\,\text{m/s}$
**Vastaus:** $0{,}50\,\text{m/s}$. Vastauksessa on kaksi merkitsevää numeroa, koska lähtöarvoissakin on kaksi.
**Järkevyys:** Tarkistus: $0{,}50\,\text{m/s} \cdot 0{,}080\,\text{T} \cdot 0{,}30\,\text{m} = 0{,}012\,\text{V}$. Puoli metriä sekunnissa on hitaampaa kuin hidas kävely. Vauhti sopii pöydällä tehtävään kiskokokeeseen.

## fy7-5-L2-01
**Annettu:** magneettivuon tiheys $B = 0{,}80\,\text{T}$ kohtisuorassa silmukan tasoa vastaan, pinta-ala aluksi $A_1 = 200\,\text{cm}^2$ ja lopuksi $A_2 = 50\,\text{cm}^2$, aika $\Delta t = 0{,}25\,\text{s}$, yksi kierros $N = 1$
**Kysytty:** silmukkaan syntyvän induktiojännitteen suuruus $|e|$ millivoltteina
**Periaate:** Kenttä pysyy samana, mutta silmukan pinta-ala pienenee. Siksi silmukan läpi kulkeva vuo $\Phi = BA$ pienenee. Vuon muutos synnyttää jännitteen induktiolain mukaan. Pinta-ala pienenee tasaisesti, joten jännite on vakio.
**Kaava:** $$\begin{aligned} \Phi &= BA \\ \Delta\Phi &= B(A_1 - A_2) \\ |e| &= N\dfrac{\Delta\Phi}{\Delta t} \\ |e| &= \dfrac{B(A_1 - A_2)}{\Delta t} \quad (N = 1) \end{aligned}$$
**Muunnokset:** $A_1 = 200\,\text{cm}^2 = 200 \cdot (0{,}01\,\text{m})^2 = 0{,}0200\,\text{m}^2$ ja $A_2 = 50\,\text{cm}^2 = 50 \cdot (0{,}01\,\text{m})^2 = 0{,}0050\,\text{m}^2$
**Sijoitus:** $A_1 - A_2 = 0{,}0200\,\text{m}^2 - 0{,}0050\,\text{m}^2 = 0{,}0150\,\text{m}^2$ ja $|e| = \dfrac{0{,}80\,\text{T} \cdot 0{,}0150\,\text{m}^2}{0{,}25\,\text{s}} = \dfrac{0{,}012\,\text{Wb}}{0{,}25\,\text{s}} = 0{,}048\,\text{V} = 48\,\text{mV}$
**Vastaus:** $48\,\text{mV}$. Vastauksessa on kaksi merkitsevää numeroa, koska kentässä $0{,}80\,\text{T}$ ja ajassa $0{,}25\,\text{s}$ on kaksi.
**Järkevyys:** Yksi kierros antaa vain kymmenien millivolttien jännitteen, vaikka kenttä on voimakas. Siksi käytännön laitteissa tarvitaan paljon kierroksia. Jos silmukka puristettaisiin kaksi kertaa nopeammin, jännite olisi kaksinkertainen.

## fy7-5-L2-02
**Annettu:** kierrosten lukumäärä $N = 50$. Kuvaajassa on yhden kierroksen läpi kulkeva magneettivuo $\Phi$ ajan $t$ funktiona.
**Kysytty:** induktiojännitteen suurin itseisarvo $|e|$ voltteina
**Periaate:** Induktiolain mukaan jännite on verrannollinen vuon muutosnopeuteen $\Delta\Phi : \Delta t$. Se on vuon kuvaajan kulmakerroin. Jännite on siis suurin siellä, missä kuvaaja on jyrkin. Se ei ole suurin siellä, missä vuo on suurin.
**Kuvaajan lukeminen:** Kuvaaja koostuu suorista osista. Aikavälillä $0$–$0{,}20\,\text{s}$ vuo kasvaa nollasta arvoon $4{,}0\,\text{mWb}$. Kulmakertoimen itseisarvo on $4{,}0\,\text{mWb} : 0{,}20\,\text{s} = 20\,\tfrac{\text{mWb}}{\text{s}}$. Aikavälillä $0{,}20$–$0{,}50\,\text{s}$ kuvaaja on vaakasuora, joten jännite on nolla. Aikavälillä $0{,}50$–$0{,}60\,\text{s}$ vuo pienenee arvosta $4{,}0\,\text{mWb}$ nollaan. Kulmakertoimen itseisarvo on $4{,}0\,\text{mWb} : 0{,}10\,\text{s} = 40\,\tfrac{\text{mWb}}{\text{s}}$. Jyrkin osa on siis $0{,}50$–$0{,}60\,\text{s}$, jossa $\Delta\Phi = 4{,}0\,\text{mWb}$ ja $\Delta t = 0{,}10\,\text{s}$.
**Kaava:** $|e| = N\dfrac{\Delta\Phi}{\Delta t}$
**Muunnokset:** $\Delta\Phi = 4{,}0\,\text{mWb} = 4{,}0 \cdot 10^{-3}\,\text{Wb}$
**Sijoitus:** $|e| = 50 \cdot \dfrac{4{,}0 \cdot 10^{-3}\,\text{Wb}}{0{,}10\,\text{s}} = 50 \cdot 0{,}040\,\text{V} = 2{,}0\,\text{V}$
**Vastaus:** $2{,}0\,\text{V}$. Vastauksessa on kaksi merkitsevää numeroa, koska kuvaajasta luetussa vuossa $4{,}0\,\text{mWb}$ on kaksi.
**Järkevyys:** Nousuvaiheessa jännite on $$\begin{aligned} &50 \cdot 4{,}0 \cdot 10^{-3}\,\text{Wb} : 0{,}20\,\text{s} \\ &= 1{,}0\,\text{V} \end{aligned}$$. Se on puolet suurimmasta, koska sama vuon muutos kestää kaksi kertaa kauemmin. Laskuvaiheessa jännitteen merkki on vastakkainen kuin nousuvaiheessa, koska vuo pienenee.

## fy7-5-L2-03
**Annettu:** kiskojen väli eli tangon kentässä oleva pituus $l = 0{,}40\,\text{m}$, vauhti $v = 3{,}0\,\text{m/s}$, magneettivuon tiheys $B = 0{,}50\,\text{T}$, vastus $R = 2{,}0\,\Omega$. Kiskojen ja tangon resistanssi on hyvin pieni.
**Kysytty:** vastuksen läpi kulkeva virta $I$ ampeereina
**Periaate:** Liikkuvan tangon päiden välille syntyy induktiojännite $e = vBl$, koska tangon elektroneihin kohdistuu magneettinen voima. Tanko, kiskot ja vastus muodostavat suljetun virtapiirin, jossa tanko toimii jännitelähteenä. Muun piirin resistanssi on pieni, joten koko jännite on vastuksen yli. Virran saa Ohmin laista.
**Kaava:** $$\begin{aligned} e &= vBl \\ e &= RI \\ I &= \dfrac{e}{R} \\ I &= \dfrac{vBl}{R} \end{aligned}$$
**Muunnokset:** Ei tarvita. Kaikki suureet ovat SI-yksiköissä.
**Sijoitus:** $e = 3{,}0\,\text{m/s} \cdot 0{,}50\,\text{T} \cdot 0{,}40\,\text{m} = 0{,}60\,\text{V}$ ja $I = \dfrac{0{,}60\,\text{V}}{2{,}0\,\Omega} = 0{,}30\,\text{A}$
**Vastaus:** $0{,}30\,\text{A}$. Vastauksessa on kaksi merkitsevää numeroa, koska lähtöarvoissakin on kaksi.
**Järkevyys:** Vuo kasvaa nopeudella $0{,}50\,\text{T} \cdot 0{,}40\,\text{m} \cdot 3{,}0\,\tfrac{\text{m}}{\text{s}} = 0{,}60\,\tfrac{\text{Wb}}{\text{s}}$. Se antaa saman jännitteen. Kun tangossa kulkee virta, kenttä kohdistaa siihen voiman $IlB = 0{,}060\,\text{N}$. Voiman suunta selviää luvussa *Lenzin laki ja pyörrevirrat*.

## fy7-5-L2-04
**Annettu:** käämin sivu $l = 5{,}0\,\text{cm}$, kierrosten lukumäärä $N = 20$, vauhti $v = 0{,}25\,\text{m/s}$, magneettivuon tiheys $B = 0{,}30\,\text{T}$ kohtisuorassa käämin tasoa vastaan
**Kysytty:** käämiin sisääntulon aikana syntyvä induktiojännite $|e|$ millivoltteina
**Periaate:** Käämi tulee kenttään. Kentässä oleva osa käämin pinta-alasta kasvaa tasaisesti. Siksi jokaisen kierroksen läpi kulkeva vuo kasvaa tasaisesti ja jännite on vakio. Ajassa $\Delta t$ käämi siirtyy matkan $v\Delta t$. Siksi vuo kasvaa määrällä $\Delta\Phi = Bl \cdot v\Delta t$.
**Kaava:** $$\begin{aligned} \Phi &= BA \\ \Delta\Phi &= Bl \cdot v\Delta t \\ |e| &= N\dfrac{\Delta\Phi}{\Delta t} \\ |e| &= N\dfrac{Bl \cdot v\Delta t}{\Delta t} \\ |e| &= NBlv \end{aligned}$$
**Muunnokset:** $l = 5{,}0\,\text{cm} = 5{,}0 \cdot 0{,}01\,\text{m} = 0{,}050\,\text{m}$
**Sijoitus:** $|e| = 20 \cdot 0{,}30\,\text{T} \cdot 0{,}050\,\text{m} \cdot 0{,}25\,\text{m/s} = 0{,}075\,\text{V} = 75\,\text{mV}$
**Vastaus:** $75\,\text{mV}$. Vastauksessa on kaksi merkitsevää numeroa, koska lähtöarvoissakin on kaksi.
**Järkevyys:** Tarkistus koko sisääntulolla: vuo kasvaa nollasta arvoon $BA = 0{,}30\,\text{T} \cdot (0{,}050\,\text{m})^2 = 7{,}5 \cdot 10^{-4}\,\text{Wb}$. Siihen kuluu aika $$
\begin{aligned}
&0{,}050\,\text{m} : 0{,}25\,\text{m/s} \\
&= 0{,}20\,\text{s}
\end{aligned}
$$. Siis $|e| = 20 \cdot 7{,}5 \cdot 10^{-4}\,\text{Wb} : 0{,}20\,\text{s} = 0{,}075\,\text{V}$.

## fy7-5-L3-01
**Annettu:** junan vauhti $v = 200\,\text{km/h}$, akselin pituus kiskosta kiskoon $l = 1524\,\text{mm}$, Maan magneettikentän pystykomponentti $B_\text{v} = 50\,\mu\text{T}$
**Kysytty:** akselin päiden välinen induktiojännite $e$ millivoltteina
**Periaate:** Akseli on metallitanko, joka liikkuu vaakasuoraan kohtisuoraan itseään vastaan. Elektroneihin kohdistuva magneettinen voima on kohtisuorassa nopeutta ja kenttää vastaan. Akselin suuntainen voima syntyy vain kentän pystykomponentista. Vaakakomponentti joko on nopeuden suuntainen tai antaa pystysuoran voiman. Siksi jännitteen antaa $e = vB_\text{v}l$.
**Kaava:** $e = vB_\text{v}l$
**Muunnokset:** $v = 200\,\text{km/h} = 200 \cdot \dfrac{1000\,\text{m}}{3600\,\text{s}} = 55{,}56\,\text{m/s}$, $l = 1524\,\text{mm} = 1524 \cdot 0{,}001\,\text{m} = 1{,}524\,\text{m}$ ja $B_\text{v} = 50\,\mu\text{T} = 50 \cdot 10^{-6}\,\text{T}$
**Sijoitus:** $$
\begin{aligned}
e &= 55{,}56\,\text{m/s} \cdot 50 \cdot 10^{-6}\,\text{T} \\
&\cdot 1{,}524\,\text{m} \\
&= 4{,}233 \cdot 10^{-3}\,\text{V} \\
&= 4{,}2\,\text{mV}
\end{aligned}
$$
**Vastaus:** $4{,}2\,\text{mV}$. Vastauksessa on kaksi merkitsevää numeroa, koska kentässä $50\,\mu\text{T}$ on kaksi.
**Järkevyys:** Maan kenttä on noin kymmenentuhannesosa laboratoriomagneetin kentästä. Siksi jännite jää millivolttien luokkaan, vaikka vauhti on suuri. Pyöräilijän vauhdilla $20\,\text{km/h}$ jännite olisi kymmenesosa tästä, noin $0{,}4\,\text{mV}$.

## fy7-5-L3-02
**Annettu:** kierrosten lukumäärä $N = 100$, pinta-ala $A = 0{,}020\,\text{m}^2$, kelan taso aluksi kohtisuorassa kenttää vastaan, puolen kierroksen kääntö ajassa $\Delta t = 0{,}10\,\text{s}$, keskimääräinen jännite $|e| = 2{,}0\,\text{mV}$
**Kysytty:** Maan magneettikentän magneettivuon tiheys $B$ mikrotesloina
**Periaate:** Aluksi yhden kierroksen läpi kulkee vuo $\Phi_1 = BA$. Puolen kierroksen jälkeen sama kenttä kulkee kierroksen läpi vastakkaisesta suunnasta, joten vuo on $\Phi_2 = -BA$. Vuon muutoksen suuruus on siis $\Delta\Phi = 2BA$. Induktiolain mukaan keskimääräinen jännite on $N \cdot 2BA : \Delta t$.
**Kaava:** $$\begin{aligned} \Phi_1 &= BA \\ \Phi_2 &= -BA \\ |\Delta\Phi| &= 2BA \\ |e| &= N\dfrac{\Delta\Phi}{\Delta t} \\ |e| &= N\dfrac{2BA}{\Delta t} \\ B &= \dfrac{|e|\,\Delta t}{2NA} \end{aligned}$$
**Muunnokset:** $|e| = 2{,}0\,\text{mV} = 2{,}0 \cdot 10^{-3}\,\text{V}$. Vastaus muunnetaan mikrotesloiksi: $1\,\text{T} = 10^{6}\,\mu\text{T}$.
**Sijoitus:** $B = \dfrac{2{,}0 \cdot 10^{-3}\,\text{V} \cdot 0{,}10\,\text{s}}{2 \cdot 100 \cdot 0{,}020\,\text{m}^2} = \dfrac{2{,}0 \cdot 10^{-4}\,\text{V}\cdot\text{s}}{4{,}0\,\text{m}^2} = 5{,}0 \cdot 10^{-5}\,\text{T} = 50\,\mu\text{T}$
**Vastaus:** $50\,\mu\text{T}$. Vastauksessa on kaksi merkitsevää numeroa, koska jännitteessä $2{,}0\,\text{mV}$ on kaksi.
**Järkevyys:** Maan magneettikenttä on Suomessa noin $50\,\mu\text{T}$, joten tulos on uskottava. Jos vuon muutokseksi otettaisiin virheellisesti $BA$, tulos olisi kaksinkertainen, $100\,\mu\text{T}$. Se on liian suuri.

## fy7-5-L3-03
**Annettu:** kierrosten lukumäärä $N = 300$, kolmion muotoinen jännitepulssi, huippuarvo $e_0 = 0{,}90\,\text{V}$, kesto $\Delta t = 40\,\text{ms}$. Aluksi magneetti on kaukana, joten vuo on nolla.
**Kysytty:** yhden kierroksen läpi kulkeva magneettivuo $\Phi$ keskimäärin milliwebereinä, kun magneetti on käämin keskellä
**Periaate:** Induktiolaista seuraa, että lyhyen aikavälin jännitteen ja keston tulo on $N$ kertaa vuon muutos. Kun pulssin aikavälit lasketaan yhteen, jännitteen kuvaajan $(t, e)$ ja aika-akselin väliin jäävä pinta-ala on $N\Delta\Phi$. Pulssin lopussa jännite on nolla, koska vuo on suurimmillaan eikä enää kasva. Silloin magneetti on käämin keskellä. Vuo kasvaa nollasta tähän arvoon, joten $\Delta\Phi = \Phi$.
**Kaava:** $$\begin{aligned} |A| &= N\Phi \\ |A| &= \tfrac{1}{2} e_0 \Delta t \\ N\Phi &= \tfrac{1}{2} e_0 \Delta t \\ \Phi &= \dfrac{e_0 \Delta t}{2 \cdot N} \end{aligned}$$
**Muunnokset:** $\Delta t = 40\,\text{ms} = 40 \cdot 0{,}001\,\text{s} = 0{,}040\,\text{s}$. Vastaus muunnetaan milliwebereiksi: $1\,\text{Wb} = 1000\,\text{mWb}$.
**Sijoitus:** $\Phi = \dfrac{0{,}90\,\text{V} \cdot 0{,}040\,\text{s}}{2 \cdot 300} = \dfrac{0{,}036\,\text{V}\cdot\text{s}}{600} = 6{,}0 \cdot 10^{-5}\,\text{Wb} = 0{,}060\,\text{mWb}$
**Vastaus:** $0{,}060\,\text{mWb}$. Vastauksessa on kaksi merkitsevää numeroa, koska huippuarvossa $0{,}90\,\text{V}$ ja kestossa $40\,\text{ms}$ on kaksi.
**Järkevyys:** Oletetaan, että käämin poikkipinta-ala on noin $2\,\text{cm}^2 = 2 \cdot 10^{-4}\,\text{m}^2$. Silloin keskimääräinen kenttä kierroksen läpi on $$\begin{aligned} &6{,}0 \cdot 10^{-5}\,\text{Wb} : 2 \cdot 10^{-4}\,\text{m}^2 \\ &= 0{,}3\,\text{T} \end{aligned}$$. Se sopii pienelle voimakkaalle magneetille. Kun magneetti lähtee käämistä, syntyy vastakkaismerkkinen pulssi, jonka pinta-ala on yhtä suuri.

## fy7-5-L1-06
**Kysytty:** miksi käämin päiden välille ei synny induktiojännitettä, kun magneetti on levossa käämissä, vaikka vuo on suuri
**Periaate:** Induktiolain mukaan käämiin syntyvä jännite on $e = -N\dfrac{\Delta\Phi}{\Delta t}$. Jännite riippuu siis siitä, kuinka nopeasti vuo muuttuu. Vuon suuruus ei ratkaise. Kun magneetti on levossa käämin suhteen, vuo pysyy vakiona. Silloin $\Delta\Phi = 0$.
**Mallivastaus:** Käämin läpi kulkeva vuo on suuri, mutta se ei muutu. Magneetti ja käämi ovat levossa toistensa suhteen. Jännite syntyy vain silloin, kun vuo muuttuu. Siksi volttimittari näyttää nollaa.

Kun magneettia liikutetaan, vuo muuttuu ja mittari näyttää jännitettä. Jännite on sitä suurempi, mitä nopeammin vuo muuttuu. Kenttä ei estä jännitteen syntymistä. Virta ei ole jännitteen edellytys. Virta on jännitteen seuraus suljetussa piirissä.

## fy7-5-L1-07
**Annettu:** ensimmäisen käämin kierrosluku $N_1 = 120$ ja jännite $e_1 = 0{,}90\,\text{V}$; toisen käämin kierrosluku $N_2 = 300$; käämit ovat muuten samanlaiset ja magneetti liikkuu samoin
**Kysytty:** toisen käämin induktiojännite $e_2$ voltteina
**Periaate:** Käämien pinta-ala on sama ja magneetti liikkuu samoin. Siksi yhden kierroksen vuon muutosnopeus $\Delta\Phi : \Delta t$ on molemmissa sama. Kierrokset ovat sarjassa, joten jännite on suoraan verrannollinen kierrosten lukumäärään.
**Kaava:** $$\begin{aligned} e_1 &= N_1\dfrac{\Delta\Phi}{\Delta t} \\ e_2 &= N_2\dfrac{\Delta\Phi}{\Delta t} \\ \dfrac{e_2}{e_1} &= \dfrac{N_2}{N_1} \\ e_2 &= \dfrac{N_2}{N_1}\,e_1 \end{aligned}$$
**Muunnokset:** Ei tarvita. Kierrosluvut ovat lukuja, ja jännite on voltteina.
**Sijoitus:** $e_2 = \dfrac{300}{120} \cdot 0{,}90\,\text{V} = 2{,}5 \cdot 0{,}90\,\text{V} = 2{,}25\,\text{V} \approx 2{,}3\,\text{V}$
**Vastaus:** $2{,}3\,\text{V}$. Vastauksessa on kaksi merkitsevää numeroa, koska jännitteessä $0{,}90\,\text{V}$ on kaksi.
**Järkevyys:** Kierroksia on yli kaksi kertaa enemmän, joten jännite on yli kaksinkertainen. Luku $2 \cdot 0{,}90\,\text{V} = 1{,}8\,\text{V}$ on pienempi ja $3 \cdot 0{,}90\,\text{V} = 2{,}7\,\text{V}$ suurempi kuin vastaus. Yhden kierroksen jännite on molemmissa sama, $0{,}90\,\text{V} : 120 = 7{,}5\,\text{mV}$.

## fy7-5-L1-08
**Annettu:** tangon pituus $l = 0{,}50\,\text{m}$, vauhti $v = 0{,}60\,\text{m/s}$, induktiojännite $e = 18\,\text{mV}$; tanko, nopeus ja kenttä ovat keskenään kohtisuorassa
**Kysytty:** magneettivuon tiheys $B$ tesloina
**Periaate:** Liikkuvan tangon elektroneihin vaikuttaa magneettinen voima. Tangon päiden välille syntyy jännite $e = vBl$. Jännite on suoraan verrannollinen magneettivuon tiheyteen. Siksi $B$ voidaan ratkaista mitatusta jännitteestä.
**Kaava:** $$\begin{aligned} e &= vBl \\ B &= \dfrac{e}{vl} \end{aligned}$$
**Muunnokset:** $e = 18\,\text{mV} = 18 \cdot 0{,}001\,\text{V} = 0{,}018\,\text{V}$
**Sijoitus:** $B = \dfrac{0{,}018\,\text{V}}{0{,}60\,\text{m/s} \cdot 0{,}50\,\text{m}} = \dfrac{0{,}018\,\text{V}}{0{,}30\,\text{m}^2/\text{s}} = 0{,}060\,\text{T}$
**Vastaus:** $0{,}060\,\text{T}$. Vastauksessa on kaksi merkitsevää numeroa, koska lähtöarvoissakin on kaksi.
**Järkevyys:** Tarkistus: $0{,}60\,\text{m/s} \cdot 0{,}060\,\text{T} \cdot 0{,}50\,\text{m} = 0{,}018\,\text{V}$. Kenttä on yli tuhat kertaa Maan magneettikenttää voimakkaampi. Se on silti selvästi heikompi kuin voimakkaan sähkömagneetin kenttä. Tämä sopii kestomagneetin lähelle.

## fy7-5-L2-05
**Annettu:** kierrosten lukumäärä $N = 120$; taulukosta yhden kierroksen vuo $\Phi$ ajan $t$ funktiona, väli $0{,}10\,\text{s}$ (esimerkkiaineisto)
**Kysytty:** induktiojännitteen suurin itseisarvo $|e|$ voltteina
**Periaate:** Induktiolain mukaan jännite on verrannollinen vuon muutosnopeuteen $\Delta\Phi : \Delta t$. Jännite on siis suurin siinä kohdassa, jossa vuo muuttuu nopeimmin. Vuo muuttuu jokaisen aikavälin aikana likimain tasaisesti. Siksi jännite on jokaisella välillä likimain vakio.
**Kuvaajan lukeminen:** Taulukon vuoarvoista lasketaan vuon muutos $\Delta\Phi$ jokaisella $0{,}10\,\text{s}$:n välillä. Nousuvaiheessa ($0$–$0{,}30\,\text{s}$) muutokset ovat $0{,}98$, $1{,}05$ ja $0{,}97\,\text{mWb}$. Suurin muutos on $1{,}05\,\text{mWb}$ välillä $0{,}10$–$0{,}20\,\text{s}$.

Välillä $0{,}30$–$0{,}40\,\text{s}$ vuo ei juuri muutu ($0{,}01\,\text{mWb}$). Laskuvaiheessa muutokset ovat $\Delta\Phi = 1{,}21\,\text{mWb}$ välillä $0{,}40$–$0{,}50\,\text{s}$ ja $1{,}20\,\text{mWb}$ välillä $0{,}50$–$0{,}60\,\text{s}$. Jyrkin yksittäinen väli on siis $0{,}40$–$0{,}50\,\text{s}$. Sillä välillä $\Delta\Phi = 1{,}21\,\text{mWb}$ ja $\Delta t = 0{,}10\,\text{s}$.
**Kaava:** $|e| = N\dfrac{\Delta\Phi}{\Delta t}$
**Muunnokset:** $\Delta\Phi = 1{,}21\,\text{mWb} = 1{,}21 \cdot 10^{-3}\,\text{Wb}$
**Sijoitus:** $|e| = 120 \cdot \dfrac{1{,}21 \cdot 10^{-3}\,\text{Wb}}{0{,}10\,\text{s}} = 120 \cdot 0{,}0121\,\text{V} = 1{,}452\,\text{V} \approx 1{,}45\,\text{V}$
**Vastaus:** $1{,}45\,\text{V}$. Vastauksessa on kolme merkitsevää numeroa, koska taulukon vuoarvoissakin on kolme. Koko laskuvaiheen keskiarvo $0{,}40$–$0{,}60\,\text{s}$ antaa likimain saman tuloksen, $1{,}45\,\text{V}$.
**Järkevyys:** Nousuvaiheessa vuo muuttuu noin $0{,}010\,\tfrac{\text{Wb}}{\text{s}}$. Silloin jännite on $120 \cdot 0{,}010\,\text{V} = 1{,}2\,\text{V}$ eli pienempi kuin laskuvaiheessa. Suurin jännite on siellä, missä vuo muuttuu nopeimmin. Se ei ole siellä, missä vuo on suurin.

## fy7-5-L2-06
**Annettu:** tangon pituus kentässä $l = 0{,}20\,\text{m}$; taulukosta jännite $e$ vauhdin $v$ funktiona (esimerkkiaineisto); tanko ja nopeus ovat kohtisuorassa kenttää vastaan
**Kysytty:** magneettivuon tiheys $B$ tesloina
**Periaate:** Liikkuvan tangon jännite on $e = vBl$. Kun $B$ ja $l$ pysyvät samoina, $e$ on suoraan verrannollinen vauhtiin $v$. Silloin $(v, e)$-pisteet ovat suoralla, joka kulkee origon kautta. Suoran kulmakerroin on $Bl$. Pisteet poikkeavat suorasta vähän mittausvirheiden takia.
**Kuvaajan lukeminen:** Sovitettu suora kulkee origosta pisteiden lomitse. Se kulkee esimerkiksi pisteen $(0{,}60\,\text{m/s};\ 18\,\text{mV})$ ja origon kautta. Suoran kulmakerroin on $k = \Delta e : \Delta v = 18\,\text{mV} : 0{,}60\,\text{m/s} = 30\,\tfrac{\text{mV}}{\text{m/s}}$. Kaikkien pisteiden osamäärät $e : v$ ovat välillä $29$–$31\,\tfrac{\text{mV}}{\text{m/s}}$. Suora kuvaa siis aineistoa hyvin.
**Kaava:** $$\begin{aligned} e &= vBl \\ e &= kv \\ k &= Bl \\ B &= \dfrac{k}{l} \end{aligned}$$
**Muunnokset:** $k = 30\,\tfrac{\text{mV}}{\text{m/s}} = 30 \cdot 0{,}001\,\tfrac{\text{V}}{\text{m/s}} = 0{,}030\,\tfrac{\text{V}}{\text{m/s}}$
**Sijoitus:** $B = \dfrac{0{,}030\,\text{V}\cdot\text{s/m}}{0{,}20\,\text{m}} = 0{,}15\,\text{T}$
**Vastaus:** $0{,}15\,\text{T}$. Vastauksessa on kaksi merkitsevää numeroa, koska pituudessa $0{,}20\,\text{m}$ ja kulmakertoimessa on kaksi.
**Järkevyys:** Tarkistus: $$\begin{aligned} &0{,}40\,\text{m/s} \cdot 0{,}15\,\text{T} \cdot 0{,}20\,\text{m} \\ &= 12\,\text{mV} \end{aligned}$$. Se vastaa taulukon arvoa $11{,}9\,\text{mV}$. Laskeminen vain yhdestä pisteestä olisi epävarmempaa kuin suoran sovitus. Yhden pisteen virhe vaikuttaisi tulokseen suoraan.

## fy7-5-L2-07
**Kysytty:** mikä opiskelijan laskussa on virheellistä
**Periaate:** Kaava $e = vBl$ johdetaan tilanteesta, jossa nopeus, tanko ja kenttä ovat keskenään kohtisuorassa. Magneettinen voima siirtää tangon mukana liikkuvia elektroneja tangon suuntaan, ja päiden välille syntyy jännite. Opiskelijan tehtävässä tanko liikkuu kentän suuntaisesti. Siksi tämä ehto ei täyty.
**Mallivastaus:** Kun tanko liikkuu kentän suuntaan, elektronien nopeus on samansuuntainen kuin kenttä. Silloin magneettinen voima on nolla. Elektronit eivät siirry tangon päähän, päihin ei kerry varausta, ja tangon päiden välille ei synny jännitettä. Opiskelijan tulos $0{,}30\,\text{V}$ on väärä.

Oikea jännite on nolla. Samaan tulokseen päätyy vuon avulla: tanko ei pyyhkäise kenttäviivojen läpi uutta pinta-alaa, joten vuo ei muutu. Kaavaa $e = vBl$ saa käyttää vain, kun kolme suuntaa ovat kohtisuorassa toisiaan vastaan.

## fy7-5-L3-04
**Annettu:** tangon pituus $l = 0{,}40\,\text{m}$, magneettivuon tiheys $B = 0{,}25\,\text{T}$, lähtö levosta, tasainen kiihtyvyys; taulukosta $e(t)$ kuudella mittauspisteellä (esimerkkiaineisto), muun muassa $e = 198\,\text{mV}$ hetkellä $t = 1{,}2\,\text{s}$
**Kysytty:** a) vaunun kiihtyvyys $a$ ($\text{m/s}^2$) ja perustelu jännitteen kasvulle; b) vaunun kulkema matka $s$ ajassa $1{,}2\,\text{s}$
**Periaate:** Tanko, nopeus ja kenttä ovat kohtisuorassa, joten tangon päiden välinen jännite on $e = vBl$. Vaunu kiihtyy tasaisesti levosta, joten $v = at$. Tästä seuraa $e = aBl \cdot t$. Jännite on siis suoraan verrannollinen aikaan. $(t, e)$-pisteiden suoran kulmakerroin on $k = aBl$.
**Kuvaajan lukeminen:** Osamäärät $e : t$ ovat $0{,}160$, $0{,}163$, $0{,}163$, $0{,}166$, $0{,}163$ ja $0{,}165\,\tfrac{\text{V}}{\text{s}}$. Jännite kasvaa siis todella suoraan verrannollisena aikaan. Origon kautta sovitetun suoran kulmakerroin on $k = 0{,}164\,\tfrac{\text{V}}{\text{s}}$ (pienimmän neliösumman sovitus). Se sopii kaikkiin osamääriin $0{,}160$–$0{,}166\,\tfrac{\text{V}}{\text{s}}$.
**Kaava:** a) $$\begin{aligned} e &= vBl \\ v &= at \\ e &= aBl \cdot t \\ k &= aBl \\ a &= \dfrac{k}{Bl} \end{aligned}$$ b) $$\begin{aligned} s &= \tfrac{1}{2}at^2 \end{aligned}$$
**Muunnokset:** $1\,\text{mV} = 0{,}001\,\text{V}$, joten $k$ on SI-yksiköissä.
**Sijoitus:** a) $a = \dfrac{0{,}164\,\text{V/s}}{0{,}25\,\text{T} \cdot 0{,}40\,\text{m}} = \dfrac{0{,}164\,\text{V/s}}{0{,}100\,\text{T}\cdot\text{m}} = 1{,}64\,\text{m/s}^2$. b) $s = \tfrac{1}{2} \cdot 1{,}64\,\text{m/s}^2 \cdot (1{,}2\,\text{s})^2 = 1{,}18\,\text{m}$
**Vastaus:** a) $a = 1{,}6\,\text{m/s}^2$. Vastauksessa on kaksi merkitsevää numeroa, koska kentässä ja pituudessa on kaksi. b) $s \approx 1{,}2\,\text{m}$.
**Järkevyys:** Hetkellä $1{,}2\,\text{s}$ vaunun vauhti on $v = 1{,}64\,\text{m/s}^2 \cdot 1{,}2\,\text{s} = 1{,}97\,\text{m/s}$. Silloin $e = 1{,}97\,\text{m/s} \cdot 0{,}25\,\text{T} \cdot 0{,}40\,\text{m} = 0{,}197\,\text{V}$. Se vastaa mitattua arvoa $198\,\text{mV}$.

## fy7-5-L3-05
**Annettu:** kierrosten lukumäärä $N = 250$; taulukosta $e(t)$ ajanhetkillä $0$–$48\,\text{ms}$ välein $4\,\text{ms}$ (esimerkkiaineisto); ennen pudotusta ja sen jälkeen vuo on nolla; jännite on nolla noin hetkellä $24\,\text{ms}$, kun magneetti on käämin keskellä
**Kysytty:** a) yhden kierroksen läpi kulkeva suurin magneettivuo $\Phi$ milliwebereinä; b) sama toisesta pulssista ja pulssien erojen selitys
**Periaate:** Induktiolaista seuraa, että lyhyen aikavälin tulo $e\,\Delta t$ on $-N\Delta\Phi$. Kun nämä tulot lasketaan yhteen koko pulssin yli, summa on jännitekuvaajan $(t, e)$ ja aika-akselin väliin jäävä pinta-ala. Se on $N$ kertaa vuon kokonaismuutos. Ensimmäisen pulssin aikana vuo kasvaa nollasta suurimpaan arvoon. Pulssin lopussa jännite on nolla, koska vuo ei enää muutu.
**Kuvaajan lukeminen:** Pinta-ala arvioidaan puolisuunnikassäännöllä. Jokaisen $4\,\text{ms}$:n välin pinta-ala on välin päiden jännitteiden keskiarvo kertaa $0{,}004\,\text{s}$. Ensimmäisen pulssin jännitteet ovat $-0{,}02$; $0{,}09$; $0{,}63$; $1{,}77$; $1{,}77$; $0{,}60$ ja $0{,}03\,\text{V}$. Summasta saadaan pinta-alan itseisarvo $$\begin{aligned} |A_\text{a}| &= 0{,}004\,\text{s} \cdot (\tfrac{1}{2}(-0{,}02) \\ &+ 0{,}09 + 0{,}63 + 1{,}77 + 1{,}77 \\ &+ 0{,}60 + \tfrac{1}{2}\cdot 0{,}03)\,\text{V} \\ &= 0{,}004\,\text{s} \cdot 4{,}865\,\text{V} \\ &= 0{,}01946\,\text{V}\cdot\text{s} \end{aligned}$$.
**Kaava:** $$\begin{aligned} e\,\Delta t &= -N\Delta\Phi \\ |A_\text{a}| &= N\Phi \\ \Phi &= \dfrac{|A_\text{a}|}{N} \end{aligned}$$
**Muunnokset:** $1\,\text{ms} = 0{,}001\,\text{s}$. Vastaus muunnetaan milliwebereiksi: $1\,\text{Wb} = 1000\,\text{mWb}$. Lisäksi $\text{V}\cdot\text{s} = \text{Wb}$.
**Sijoitus:** a) $\Phi = \dfrac{0{,}01946\,\text{V}\cdot\text{s}}{250} = 7{,}78 \cdot 10^{-5}\,\text{Wb} = 0{,}0778\,\text{mWb}$. b) Toisen pulssin ($24$–$48\,\text{ms}$) pinta-ala on samalla tavalla laskien $-0{,}01968\,\text{V}\cdot\text{s}$. Siis $\Phi = 0{,}01968\,\text{V}\cdot\text{s} : 250 = 0{,}0787\,\text{mWb}$.
**Vastaus:** a) $\Phi \approx 0{,}078\,\text{mWb}$. Vastauksessa on kaksi merkitsevää numeroa, koska jännitteet on annettu kahden desimaalin tarkkuudella ja pinta-ala on arvio. b) Toisesta pulssista saadaan $0{,}079\,\text{mWb}$, eli sama vuo. Ensimmäisessä pulssissa vuo kasvaa, ja toisessa se pienenee takaisin nollaan.

Siksi jännitteiden etumerkit ovat vastakkaiset. Vuon kokonaismuutos on kummassakin pulssissa yhtä suuri, joten pinta-alat ovat itseisarvoltaan yhtä suuret. Magneetti kiihtyy pudotessaan. Siksi sama vuon muutos tapahtuu toisessa pulssissa lyhyemmässä ajassa. Pulssi on kapeampi ja korkeampi.
**Järkevyys:** Pulssien pinta-alat eroavat toisistaan noin $1\,\%$, joten mittausaineisto on sisäisesti johdonmukainen. Kolmion likiarvo $\tfrac{1}{2} \cdot 1{,}8\,\text{V} \cdot 0{,}020\,\text{s} = 0{,}018\,\text{V}\cdot\text{s}$ antaa saman suuruusluokan.

## fy7-5-L1-09
**Kysytty:** viiden tilanteen järjestys induktiojännitteen suuruuden $|e|$ mukaan pienimmästä suurimpaan.
**Periaate:** Käämiin syntyvä jännite riippuu kahdesta asiasta: yhden kierroksen vuon muutosnopeudesta ja kierrosten lukumäärästä, $|e| = N\dfrac{\Delta\Phi}{\Delta t}$. Se ei riipu vuon suuruudesta. Yksittäisessä silmukassa $N = 1$. Kenttää vastaan kohtisuoraan liikkuvan tangon jännite on $e = vBl$.
**Mallivastaus:** Lasketaan kunkin tilanteen jännite.

Tilanne A:

$|e_\text{A}| = 200 \cdot \dfrac{3{,}0 \cdot 10^{-3}\,\text{Wb}}{0{,}50\,\text{s}}$

$|e_\text{A}| = 1{,}2\,\text{V}$

Tilanne B:

$|e_\text{B}| = 50 \cdot \dfrac{6{,}0 \cdot 10^{-3}\,\text{Wb}}{0{,}10\,\text{s}}$

$|e_\text{B}| = 3{,}0\,\text{V}$

Tilanteessa C sähkömagneetin virta on vakio, joten vuo ei muutu. Siis $\Delta\Phi = 0$ ja $e_\text{C} = 0$. Suuri vuo $8{,}0\,\text{mWb}$ ja suuri kierrosluku eivät muuta tätä.

Tilanne D:

$e_\text{D} = 4{,}0\,\text{m/s} \cdot 0{,}30\,\text{T} \cdot 0{,}50\,\text{m}$

$e_\text{D} = 0{,}60\,\text{V}$

Tilanne E, jossa $N = 1$:

$|e_\text{E}| = \dfrac{40 \cdot 10^{-3}\,\text{Wb}}{0{,}020\,\text{s}}$

$|e_\text{E}| = 2{,}0\,\text{V}$

Induktiojännitteen suuruuden mukaan järjestys pienimmästä suurimpaan on C ($0\,\text{V}$), D ($0{,}60\,\text{V}$), A ($1{,}2\,\text{V}$), E ($2{,}0\,\text{V}$) ja B ($3{,}0\,\text{V}$). Tilanteessa E vuo pienenee. Siksi jännitteen etumerkki on vastakkainen kuin silloin, kun vuo kasvaa. Järjestyksessä verrataan kuitenkin vain suuruuksia.

Jos kierrosten lukumäärän unohtaa, tilanteiden A ja B jännitteiksi tulee vain $6{,}0\,\text{mV}$ ja $60\,\text{mV}$. Silloin ne siirtyvät väärin heti tilanteen C jälkeen. Jos jännitteen luulee riippuvan vuon suuruudesta eikä sen muutoksesta, tilanteen C suuri vuo näyttää antavan suurimman jännitteen. Silloin C siirtyy väärin järjestyksen loppuun.

**Järkevyys:** Tilanteessa E vuo muuttuu nopeimmin, $2{,}0\,\tfrac{\text{Wb}}{\text{s}}$. Silti tilanteen B $50$ kierrosta nostaa sen jännitteen suurimmaksi.

## fy7-5-L2-08
**Annettu:** kierrosten lukumäärä $N = 200$. Kuvaajassa on yhden kierroksen läpi kulkeva magneettivuo $\Phi$ ajan $t$ funktiona. Aikaväli on $0$–$0{,}40\,\text{s}$.
**Kysytty:** keskimääräisen induktiojännitteen itseisarvo $|e_\text{ka}|$ voltteina
**Periaate:** Induktiolain mukaan jännite riippuu vuon muutoksesta $\Delta\Phi$. Se ei riipu siitä, kuinka suuri vuo on. Muutos on loppuarvo miinus alkuarvo. Näin lasketaan myös silloin, kun vuo kulkee nollan kautta ja vaihtaa merkkiä. Kuvaaja on tällä välillä suora. Siksi keskimääräinen jännite on koko välin jännite.
**Kuvaajan lukeminen:** Hetkellä $0$ vuo on $\Phi_1 = 5{,}0\,\text{mWb}$. Hetkellä $0{,}40\,\text{s}$ vuo on $\Phi_2 = -3{,}0\,\text{mWb}$. Vuon muutos on $\Delta\Phi = \Phi_2 - \Phi_1 = -3{,}0\,\text{mWb} - 5{,}0\,\text{mWb} = -8{,}0\,\text{mWb}$. Sen itseisarvo on $8{,}0\,\text{mWb}$. Aika on $\Delta t = 0{,}40\,\text{s} - 0 = 0{,}40\,\text{s}$.
**Kaava:** $|e_\text{ka}| = N\dfrac{|\Delta\Phi|}{\Delta t}$
**Muunnokset:** $|\Delta\Phi| = 8{,}0\,\text{mWb} = 8{,}0 \cdot 10^{-3}\,\text{Wb}$
**Sijoitus:** $|e_\text{ka}| = 200 \cdot \dfrac{8{,}0 \cdot 10^{-3}\,\text{Wb}}{0{,}40\,\text{s}} = 200 \cdot 0{,}020\,\text{V} = 4{,}0\,\text{V}$
**Vastaus:** $4{,}0\,\text{V}$. Vastauksessa on kaksi merkitsevää numeroa, koska kuvaajasta luetuissa vuoissa $5{,}0\,\text{mWb}$ ja $-3{,}0\,\text{mWb}$ on kaksi.
**Järkevyys:** Jos käyttäisi vain loppuarvoa $3{,}0\,\text{mWb}$, tulos olisi $$\begin{aligned} &200 \cdot 3{,}0 \cdot 10^{-3}\,\text{Wb} : 0{,}40\,\text{s} \\ &= 1{,}5\,\text{V} \end{aligned}$$. Se on liian pieni, koska vuo kulkee nollan kautta ja muutos on suurempi kuin kumpikaan arvo yksin. Kuvaajan kulmakerroin $$
\begin{aligned}
&-8{,}0\,\text{mWb} : 0{,}40\,\text{s} \\
&= -20\,\tfrac{\text{mWb}}{\text{s}}
\end{aligned}
$$ antaa saman tuloksen: $200 \cdot 0{,}020\,\text{V} = 4{,}0\,\text{V}$.

## fy7-5-L1-10
**Kysytty:** miksi liikkuvan tangon päiden välille syntyy jännite
**Periaate:** Magneettikenttä kohdistaa liikkuvaan varaukseen voiman. Kun nopeus on kohtisuorassa kenttää vastaan, voiman suuruus on $F_\text{m} = |q|vB$.
**Mallivastaus:** Tangon johtavuuselektronit liikkuvat tangon mukana, joten magneettikenttä kohdistaa niihin voiman tangon suuntaan. Elektroneja siirtyy toiseen päähän, ja toiseen päähän jää elektronivajaus eli sieltä puuttuu elektroneja. Erimerkkisten varausten välille syntyy jännite.

## fy7-5-L2-09
**Kysytty:** miksi varausten siirtyminen loppuu ja jännite muuttuu vakioksi
**Periaate:** Liikkuvan tangon elektroniin kohdistuu magneettinen voima $|q|vB$. Päihin kertyneillä varauksilla on sähkökenttä. Se kohdistaa elektroniin sähköisen voiman $|q|E$ vastakkaiseen suuntaan.
**Mallivastaus:** Mitä enemmän varausta päihin kertyy, sitä voimakkaampi tangon sähkökenttä on. Siirtyminen loppuu, kun $|q|E = |q|vB$ eli $E = vB$. Tangon sähkökenttä on homogeeninen, joten jännite on sähkökentän voimakkuuden ja tangon pituuden tulo: $e = El = vBl$. Kun vauhti on vakio, jännite pysyy vakiona.
