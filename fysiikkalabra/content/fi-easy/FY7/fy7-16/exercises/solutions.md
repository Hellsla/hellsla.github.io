## fy7-16-L1-01
**Annettu:** vaimennuskerroin $a = 0{,}18\,\text{dB/km}$, kuidun pituus $L = 50\,\text{km}$
**Kysytty:** kuidun vaimennus $A$ desibeleinä
**Periaate:** Kuitu on koko matkalta samanlaista, joten jokainen kilometri vaimentaa saman määrän desibelejä, ja desibelit lasketaan yhteen. Koko kuidun vaimennus on vaimennuskerroin kertaa pituus.
**Kaava:** $A = aL$
**Muunnokset:** Ei tarvita: kilometrit supistuvat tulossa, ja vaimennus saadaan desibeleinä.
**Sijoitus:** $A = 0{,}18\,\tfrac{\text{dB}}{\text{km}} \cdot 50\,\text{km} = 9{,}0\,\text{dB}$
**Vastaus:** $9{,}0\,\text{dB}$, kaksi merkitsevää numeroa kuten vaimennuskerroin $0{,}18\,\text{dB/km}$.
**Järkevyys:** $9\,\text{dB}$ on vähän alle $10\,\text{dB}$, joten tehosta on jäljellä vähän yli kymmenesosa. Se sopii siihen, että teho puolittuu noin $17\,\text{km}$:n matkalla: $50\,\text{km}$ on noin kolme puolittumista, ja $0{,}5^3 \approx 0{,}13$.

## fy7-16-L1-02
**Annettu:** teho alussa $P_0 = 2{,}0\,\text{mW}$, teho lopussa $P = 0{,}50\,\text{mW}$
**Kysytty:** vaimennus $A$ desibeleinä
**Periaate:** Vaimennus desibeleinä määritellään tehojen suhteen kymmenkantaisesta logaritmista. Teho pienenee, joten suhde $P_0 : P$ on suurempi kuin yksi ja vaimennus positiivinen.
**Kaava:** $A = 10\,\text{dB} \cdot \lg \dfrac{P_0}{P}$
**Muunnokset:** Ei tarvita: kumpikin teho on milliwatteina, ja yksikkö supistuu.
**Sijoitus:** $A = 10\,\text{dB} \cdot \lg \dfrac{2{,}0\,\text{mW}}{0{,}50\,\text{mW}} = 10\,\text{dB} \cdot \lg 4{,}0 = 6{,}021\,\text{dB}$
**Vastaus:** $6{,}0\,\text{dB}$, kaksi merkitsevää numeroa kuten tehot.
**Järkevyys:** Teho pienenee neljäsosaan eli puolittuu kahdesti. Yksi puolittuminen on noin $3\,\text{dB}$, joten kaksi on noin $6\,\text{dB}$, kuten tuloksessa.

## fy7-16-L1-03
**Annettu:** pyörrevirtasilmukan resistanssi $R = 0{,}010\,\Omega$, virran tehollinen arvo $I = 400\,\text{A}$
**Kysytty:** teho $P$, jolla sähköenergia muuttuu pohjan sisäenergiaksi, kilowatteina
**Periaate:** Pyörrevirta kulkee pohjan resistanssin läpi. Resistanssissa sähköenergia muuttuu sisäenergiaksi teholla $RI^2$. Vaihtovirralla kaava antaa keskimääräisen tehon, kun $I$ on virran tehollinen arvo. Tehollinen arvo on se tasavirran arvo, joka antaisi saman tehon (luku *Generaattori ja vaihtovirta*).
**Kaava:** $P = RI^2$
**Muunnokset:** Lopuksi $1\,\text{kW} = 1000\,\text{W}$.
**Sijoitus:** $P = 0{,}010\,\Omega \cdot (400\,\text{A})^2 = 0{,}010\,\Omega \cdot 160\,000\,\text{A}^2 = 1600\,\text{W} = 1{,}6\,\text{kW}$
**Vastaus:** $1{,}6\,\text{kW}$, kaksi merkitsevää numeroa kuten resistanssi $0{,}010\,\Omega$.
**Järkevyys:** Induktiolieden keittoalueen teho on yleensä joitakin kilowatteja, joten $1{,}6\,\text{kW}$ on oikeaa suuruusluokkaa. Yksiköt: $\Omega \cdot \text{A}^2 = \text{V} \cdot \text{A} = \text{W}$.

## fy7-16-L1-04
**Annettu:** magneettivuon tiheyden huippuarvo $B_0 = 0{,}50\,\text{mT}$, yhden kierroksen pinta-ala $A = 12\,\text{cm}^2$, kenttä homogeeninen ja kohtisuorassa käämin tasoa vastaan
**Kysytty:** vuon huippuarvo $\Phi_0$ yhden kierroksen läpi mikroweebereinä
**Periaate:** Homogeenisessa kentässä, joka on kohtisuorassa pintaa vastaan, vuo on magneettivuon tiheys kertaa pinta-ala (luku *Sähkömagneettinen induktio*). Kun vuon tiheys on suurimmillaan, myös vuo on suurimmillaan.
**Kaava:** $\Phi = BA$, joten $\Phi_0 = B_0 A$
**Muunnokset:** $B_0 = 0{,}50\,\text{mT} = 0{,}50 \cdot 10^{-3}\,\text{T}$ ja $A = 12\,\text{cm}^2 = 12 \cdot (0{,}01\,\text{m})^2 = 1{,}2 \cdot 10^{-3}\,\text{m}^2$. Lopuksi $1\,\text{Wb} = 10^{6}\,\mu\text{Wb}$.
**Sijoitus:** $\Phi_0 = 0{,}50 \cdot 10^{-3}\,\text{T} \cdot 1{,}2 \cdot 10^{-3}\,\text{m}^2 = 6{,}0 \cdot 10^{-7}\,\text{Wb} = 0{,}60\,\mu\text{Wb}$
**Vastaus:** $0{,}60\,\mu\text{Wb}$, kaksi merkitsevää numeroa kuten lähtötiedot.
**Järkevyys:** Yksiköt: $\text{T} \cdot \text{m}^2 = \text{Wb}$. Vuo on pieni, koska sekä kenttä että pinta-ala ovat pieniä. Suuren taajuuden vuoksi näinkin pieni vuo indusoi käämiin voltteja.

## fy7-16-L1-05
**Annettu:** laturin ottama teho $P_\text{otto} = 10{,}0\,\text{W}$, akkuun siirtyvä teho $P_\text{akku} = 7{,}2\,\text{W}$
**Kysytty:** latauksen hyötysuhde $\eta$ prosentteina
**Periaate:** Hyötysuhde on hyödyllisen tehon osuus otetusta tehosta. Hyödyllinen teho on tässä akkuun siirtyvä teho. Loput muuttuu laturin ja puhelimen käämien ja elektroniikan sisäenergiaksi.
**Kaava:** $\eta = \dfrac{P_\text{akku}}{P_\text{otto}}$
**Muunnokset:** Ei tarvita: kumpikin teho on watteina. Lopuksi suhde kerrotaan sadalla prosenteiksi.
**Sijoitus:** $\eta = \dfrac{7{,}2\,\text{W}}{10{,}0\,\text{W}} = 0{,}72 = 72\,\%$
**Vastaus:** $72\,\%$, kaksi merkitsevää numeroa kuten akkuun siirtyvä teho $7{,}2\,\text{W}$.
**Järkevyys:** Hyötysuhde on alle $100\,\%$, kuten pitää. Hukkaan menee $10{,}0\,\text{W} - 7{,}2\,\text{W} = 2{,}8\,\text{W}$, mikä näkyy siinä, että laturi ja puhelin lämpenevät latauksen aikana.

## fy7-16-L2-01
**Annettu:** kierrosten lukumäärä $N = 10$, taajuus $f = 140\,\text{kHz}$, vuon huippuarvo yhden kierroksen läpi $\Phi_0 = 0{,}40\,\mu\text{Wb}$
**Kysytty:** indusoituvan jännitteen huippuarvo $e_0$
**Periaate:** Vuo vaihtelee sinimuotoisesti, joten jokaiseen kierrokseen indusoituu sinimuotoinen jännite. Sen huippuarvo on vuon muutosnopeuden huippuarvo $2\pi f \cdot \Phi_0$, kuten generaattorissa. Kierrosten jännitteet summautuvat.
**Kaava:** $e_0 = N \cdot 2\pi f \cdot \Phi_0$
**Muunnokset:** $f = 140\,\text{kHz} = 140 \cdot 1000\,\text{Hz} = 1{,}40 \cdot 10^{5}\,\text{Hz}$ ja $\Phi_0 = 0{,}40\,\mu\text{Wb} = 0{,}40 \cdot 10^{-6}\,\text{Wb}$
**Sijoitus:** $$\begin{aligned} e_0 &= 10 \cdot 2\pi \cdot 1{,}40 \cdot 10^{5}\,\text{Hz} \\ &\cdot 0{,}40 \cdot 10^{-6}\,\text{Wb} \\ &= 3{,}519\,\text{V} \end{aligned}$$
**Vastaus:** $3{,}5\,\text{V}$, kaksi merkitsevää numeroa kuten vuo $0{,}40\,\mu\text{Wb}$.
**Järkevyys:** Yksiköt: $\text{Hz} \cdot \text{Wb} = \tfrac{1}{\text{s}} \cdot \text{V}\cdot\text{s} = \text{V}$. Muutaman voltin jännite riittää puhelimen elektroniikalle, joka tasasuuntaa sen eli muuttaa sen tasajännitteeksi akun lataamista varten.

## fy7-16-L2-02
**Annettu:** lähetetty teho $P_0 = 1{,}0\,\text{mW}$, pienin vastaanotettava teho $P = 1{,}0\,\mu\text{W}$, vaimennuskerroin $a = 0{,}20\,\text{dB/km}$
**Kysytty:** yhteyden suurin pituus $L$ kilometreinä
**Periaate:** Vastaanotin tunnistaa pulssit, kun teho on vähintään $1{,}0\,\mu\text{W}$. Siksi suurin sallittu vaimennus saadaan tehojen suhteesta. Kuitu on koko matkalta samanlaista, joten vaimennus on $A = aL$. Tästä kaavasta ratkaistaan pituus.
**Kaava:** $$\begin{aligned} A &= 10\,\text{dB} \cdot \lg\frac{P_0}{P} \\ A &= aL \\ L &= \frac{A}{a} \end{aligned}$$
**Muunnokset:** $P_0 = 1{,}0\,\text{mW} = 1{,}0 \cdot 10^{-3}\,\text{W}$ ja $P = 1{,}0\,\mu\text{W} = 1{,}0 \cdot 10^{-6}\,\text{W}$
**Sijoitus:** $A = 10\,\text{dB} \cdot \lg \dfrac{1{,}0 \cdot 10^{-3}\,\text{W}}{1{,}0 \cdot 10^{-6}\,\text{W}} = 10\,\text{dB} \cdot \lg 1000 = 30\,\text{dB}$, joten $L = \dfrac{30\,\text{dB}}{0{,}20\,\text{dB/km}} = 150\,\text{km}$
**Vastaus:** $150\,\text{km}$ eli $1{,}5 \cdot 10^{2}\,\text{km}$, kaksi merkitsevää numeroa kuten vaimennuskerroin $0{,}20\,\text{dB/km}$.
**Järkevyys:** Teho saa pienentyä tuhannesosaan, eli kolme kertaa kymmenesosaan, mikä on $3 \cdot 10\,\text{dB}$. Kun jokainen $10\,\text{dB}$ vaatii $50\,\text{km}$ kuitua, pituus on $150\,\text{km}$. Se on samaa suuruusluokkaa kuin todellisten yhteyksien vahvistinväli.

## fy7-16-L2-03
**Annettu:** keittoalueen teho $P = 2{,}0\,\text{kW}$, veteen siirtyvä osuus $\eta = 85\,\%$, veden massa $m = 1{,}5\,\text{kg}$, alkulämpötila $15\,{}^\circ\text{C}$, loppulämpötila $100\,{}^\circ\text{C}$, taulukosta veden ominaislämpökapasiteetti $c = 4190\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}}$
**Kysytty:** lämmitysaika $t$ minuutteina
**Periaate:** Vesi pysyy nesteenä koko lämmityksen ajan, joten sen tarvitsema energia on $Q = cm\Delta T$. Pyörrevirrat lämmittävät pohjaa. Oletuksen mukaan $85\,\%$ lieden ottamasta tehosta siirtyy veteen, joten veteen siirtyvä teho on $\eta P$. Aika on energia jaettuna teholla.
**Kaava:** $$\begin{aligned} Q &= cm\Delta T \\ Q &= \eta P t \\ \eta P t &= cm\Delta T \\ t &= \frac{cm\Delta T}{\eta P} \end{aligned}$$
**Muunnokset:** $\Delta T = 100\,{}^\circ\text{C} - 15\,{}^\circ\text{C} = 85\,{}^\circ\text{C} = 85\,\text{K}$ (lämpötilaero on sama celsiusasteina ja kelvineinä), $P = 2{,}0\,\text{kW} = 2000\,\text{W}$ ja $\eta = 85\,\% = 0{,}85$. Lopuksi $1\,\text{min} = 60\,\text{s}$.
**Sijoitus:** $t = \dfrac{4190\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}} \cdot 1{,}5\,\text{kg} \cdot 85\,\text{K}}{0{,}85 \cdot 2000\,\text{W}} = \dfrac{534\,225\,\text{J}}{1700\,\text{W}} = 314{,}3\,\text{s} = 5{,}238\,\text{min}$
**Vastaus:** $5{,}2\,\text{min}$, kaksi merkitsevää numeroa kuten teho $2{,}0\,\text{kW}$ ja massa $1{,}5\,\text{kg}$.
**Järkevyys:** Noin puolentoista litran vesimäärä kiehuu induktioliedellä kokemuksen mukaan muutamassa minuutissa. Arvio pyöreillä luvuilla: $4000 \cdot 1{,}5 \cdot 85 \approx 500\,000\,\text{J}$ ja $500\,000\,\text{J} : 1700\,\text{W} \approx 300\,\text{s} = 5\,\text{min}$.

## fy7-16-L2-04
**Annettu:** mittauksesta johtolaturin energia $E_1 = 14{,}26\,\text{Wh}$ ja latausalustan energia $E_2 = 21{,}01\,\text{Wh}$ yhtä latausta kohti, $365$ latausta vuodessa
**Kysytty:** latausalustan ylimääräinen energiankulutus $\Delta E$ vuodessa kilowattitunteina
**Periaate:** Jokaisessa latauksessa alusta ottaa pistorasiasta $E_2 - E_1$ enemmän energiaa kuin johtolaturi. Oletuksen mukaan puhelin ladataan joka päivä samalla tavalla tyhjästä täyteen. Siksi vuoden lisäys on yhden latauksen lisäys kertaa latausten määrä.
**Kaava:** $\Delta E = 365 \cdot (E_2 - E_1)$
**Muunnokset:** Lopuksi $1\,\text{kWh} = 1000\,\text{Wh}$.
**Sijoitus:** $$\begin{aligned} &\Delta E \\ &= 365 \cdot (21{,}01\,\text{Wh} - 14{,}26\,\text{Wh}) \\ &= 365 \cdot 6{,}75\,\text{Wh} \\ &= 2463{,}75\,\text{Wh} \\ &= 2{,}464\,\text{kWh} \end{aligned}$$
**Vastaus:** $2{,}46\,\text{kWh}$, kolme merkitsevää numeroa kuten erotus $6{,}75\,\text{Wh}$.
**Järkevyys:** Arvio: noin $7\,\text{Wh}$ päivässä on noin $2{,}5\,\text{kWh}$ vuodessa. Määrä on pieni yhdelle ihmiselle, suunnilleen saman verran kuin $1\,\text{kW}$:n vedenkeitin käyttää kahdessa ja puolessa tunnissa, mutta miljoonien puhelinten yhteinen hukka on suuri.

## fy7-16-L3-01
**Annettu:** kaapelin pituus $L = 1172\,\text{km}$, vaimennuskerroin $a = 0{,}18\,\text{dB/km}$, yhden osuuden suurin vaimennus $A_\text{max} = 20\,\text{dB}$
**Kysytty:** vahvistimien vähimmäismäärä
**Periaate:** Kuitu on koko matkalta samanlaista, joten osuuden vaimennus on $A = a\,l$, missä $l$ on osuuden pituus. Osuus saa olla enintään niin pitkä, että vaimennus on $20\,\text{dB}$. Osuuksia tarvitaan niin monta, että ne kattavat koko kaapelin. Lähetin ja vastaanotin ovat kaapelin päissä, joten vahvistimia on yksi vähemmän kuin osuuksia.
**Kaava:** $$\begin{aligned} A_\text{max} &= a\,l_\text{max} \\ l_\text{max} &= \frac{A_\text{max}}{a} \\ k &\ge \frac{L}{l_\text{max}} \\ \text{vahvistimien määrä} &= k - 1 \end{aligned}$$
**Muunnokset:** Ei tarvita: pituudet ovat kilometreinä ja vaimennukset desibeleinä.
**Sijoitus:** $l_\text{max} = \dfrac{20\,\text{dB}}{0{,}18\,\text{dB/km}} = 111{,}1\,\text{km}$, joten $\dfrac{L}{l_\text{max}} = \dfrac{1172\,\text{km}}{111{,}1\,\text{km}} = 10{,}55$. Osuuksia tarvitaan siis $k = 11$, ja vahvistimia $11 - 1 = 10$.
**Vastaus:** vähintään $10$ vahvistinta. Lukumäärä on kokonaisluku, ja se pyöristetään ylöspäin osuuksien määränä, koska $10$ osuutta olisi liian pitkiä.
**Järkevyys:** Koko kaapelin vaimennus olisi ilman vahvistimia $$\begin{aligned} &0{,}18\,\text{dB/km} \cdot 1172\,\text{km} \\ &= 211\,\text{dB} \end{aligned}$$. Silloin osuuksia olisi $211\,\text{dB} : 20\,\text{dB} \approx 10{,}5$. Osuuden pituus $1172\,\text{km} : 11 = 107\,\text{km}$ on hieman yli todellisten yhteyksien tyypillisen $50$–$100\,\text{km}$:n vahvistinvälin.

## fy7-16-L3-02
**Annettu:** taajuus $f = 25\,\text{kHz}$, magneettivuon tiheyden huippuarvo $B_0 = 4{,}0\,\text{mT}$, silmukan säde $r = 8{,}0\,\text{cm}$, silmukan resistanssi $R = 0{,}050\,\Omega$, kenttä homogeeninen ja kohtisuorassa pohjaa vastaan
**Kysytty:** pohjan lämpenemisen keskimääräinen teho $P$ kilowatteina
**Periaate:** Silmukan läpi kulkeva vuo $\Phi = BA$ vaihtelee sinimuotoisesti. Siksi silmukkaan indusoituu sinimuotoinen jännite, jonka huippuarvo on $e_0 = 2\pi f \cdot \Phi_0$ kuten yhden kierroksen generaattorissa (luku *Generaattori ja vaihtovirta*). Pyörrevirran sähköenergia muuttuu resistanssissa sisäenergiaksi. Keskimääräinen teho lasketaan tehollisesta jännitteestä $U = e_0 : \sqrt{2}$.
**Kaava:** $$\begin{aligned} \Phi_0 &= B_0 \cdot \pi r^2 \\ e_0 &= 2\pi f \cdot \Phi_0 \\ U &= \frac{e_0}{\sqrt{2}} \\ P &= \frac{U^2}{R} \\ &= \frac{e_0^2}{2R} \\ &= \frac{(2\pi f \cdot B_0 \cdot \pi r^2)^2}{2R} \end{aligned}$$
**Muunnokset:** $f = 25\,\text{kHz} = 25 \cdot 1000\,\text{Hz} = 2{,}5 \cdot 10^{4}\,\text{Hz}$, $B_0 = 4{,}0\,\text{mT} = 4{,}0 \cdot 10^{-3}\,\text{T}$ ja $r = 8{,}0\,\text{cm} = 8{,}0 \cdot 0{,}01\,\text{m} = 0{,}080\,\text{m}$. Lopuksi $1\,\text{kW} = 1000\,\text{W}$.
**Sijoitus:** $$\begin{aligned} e_0 &= 2\pi \cdot 2{,}5 \cdot 10^{4}\,\text{Hz} \\ &\cdot 4{,}0 \cdot 10^{-3}\,\text{T} \cdot \pi \cdot (0{,}080\,\text{m})^2 \\ &= 12{,}63\,\text{V} \end{aligned}$$, joten $P = \dfrac{(12{,}63\,\text{V})^2}{2 \cdot 0{,}050\,\Omega} = 1596\,\text{W} = 1{,}596\,\text{kW}$
**Vastaus:** $1{,}6\,\text{kW}$, kaksi merkitsevää numeroa kuten vuon tiheys $4{,}0\,\text{mT}$, säde $8{,}0\,\text{cm}$ ja resistanssi $0{,}050\,\Omega$.
**Järkevyys:** Tehollinen jännite on $12{,}63\,\text{V} : \sqrt{2} = 8{,}93\,\text{V}$ ja tehollinen virta $8{,}93\,\text{V} : 0{,}050\,\Omega = 179\,\text{A}$; teho $8{,}93\,\text{V} \cdot 179\,\text{A} \approx 1600\,\text{W}$ täsmää. Tulos on keittoalueen tehon suuruusluokkaa. Pyörrevirran oma kenttä pienentää todellisuudessa virtaa, joten tulos on yläraja.

## fy7-16-L3-03
**Annettu:** lähetetty teho $P_0 = 1{,}0\,\text{mW}$, pienin tarvittava teho $P = 10\,\mu\text{W}$, vaimennuskerroin $a = 0{,}20\,\text{dB/km}$, neljä liitosta, joista kukin vaimentaa $0{,}50\,\text{dB}$, lasin taitekerroin $n = 1{,}47$, valon nopeus tyhjiössä $c = 3{,}00 \cdot 10^8\,\text{m/s}$
**Kysytty:** valopulssin kulkuaika $t$ pisimmän yhteyden päästä päähän millisekunteina
**Periaate:** Yhteyden koko vaimennus saa olla enintään tehojen suhteen antama määrä. Desibelit lasketaan yhteen. Kuidulle jää se osa vaimennuksesta, joka ei kulu liitoksiin, ja siitä saadaan suurin pituus. Lasissa valo etenee nopeudella $v = c : n$ (luku *Kokonaisheijastuminen ja valokuitu*). Akselin suuntainen pulssi kulkee koko kuidun pituuden.
**Kaava:** $$\begin{aligned} A &= 10\,\text{dB} \cdot \lg\frac{P_0}{P} \\ A &= aL + 4 \cdot 0{,}50\,\text{dB} \\ L &= \frac{A - 4 \cdot 0{,}50\,\text{dB}}{a} \\ v &= \frac{c}{n} \\ t &= \frac{L}{v} \\ &= \frac{nL}{c} \end{aligned}$$
**Muunnokset:** $P_0 = 1{,}0\,\text{mW} = 1{,}0 \cdot 10^{-3}\,\text{W}$, $P = 10\,\mu\text{W} = 1{,}0 \cdot 10^{-5}\,\text{W}$; pituus $90\,\text{km} = 90 \cdot 1000\,\text{m}$; lopuksi $1\,\text{s} = 1000\,\text{ms}$.
**Sijoitus:** $A = 10\,\text{dB} \cdot \lg \dfrac{1{,}0 \cdot 10^{-3}\,\text{W}}{1{,}0 \cdot 10^{-5}\,\text{W}} = 10\,\text{dB} \cdot \lg 100 = 20\,\text{dB}$, $L = \dfrac{20\,\text{dB} - 2{,}0\,\text{dB}}{0{,}20\,\text{dB/km}} = 90\,\text{km} = 90\,000\,\text{m}$, joten $t = \dfrac{1{,}47 \cdot 90\,000\,\text{m}}{3{,}00 \cdot 10^8\,\text{m/s}} = 4{,}41 \cdot 10^{-4}\,\text{s} = 0{,}441\,\text{ms}$
**Vastaus:** $0{,}44\,\text{ms}$, kaksi merkitsevää numeroa kuten tehot ja vaimennuskerroin.
**Järkevyys:** Ilman liitoksia kuitu voisi olla $100\,\text{km}$, joten liitokset lyhentävät yhteyttä vähän, kuten pitää. Lasissa valo kulkee noin $200\,\text{km}$ millisekunnissa, joten $90\,\text{km}$:iin kuluu vajaa puoli millisekuntia.

## fy7-16-L1-06
**Kysytty:** miksi induktiolieden lasilevy ei lämpene itsestään, vaikka kelan magneettikenttä kulkee sen läpi
**Periaate:** Induktioliedessä kela tekee muuttuvan magneettikentän. Muuttuva magneettivuo saa sähköä johtavassa kappaleessa aikaan pyörrevirtoja. Pyörrevirta on sähkövirta, joka kiertää kappaleessa. Se muuttaa sähköenergiaa sisäenergiaksi resistanssissa teholla $RI^2$. Lämpeneminen vaatii siis sen, että kappaleessa voi kulkea sähkövirta.
**Mallivastaus:** Lasi ei johda sähköä, joten siihen ei synny pyörrevirtoja, jotka muuttaisivat sähköenergiaa sisäenergiaksi. Väite, että lasi estää magneettikentän kulun, on väärä: kenttä kulkee lasin läpi ja lämmittää kattilan pohjaa.

Väite, että sulamislämpötila estää lämpenemisen, on väärä: lämpeneminen riippuu virrasta eikä sulamislämpötilasta. Väite, että pyörrevirrat kumoavat toisensa Lenzin lain mukaan, on väärä: Lenzin laki kertoo virran suunnan, mutta ei poista virtaa.

## fy7-16-L1-07
**Annettu:** teho alussa $P_0 = 4{,}0\,\text{mW}$, vaimennuskerroin $a = 0{,}20\,\text{dB/km}$, pituus $L = 45\,\text{km}$
**Kysytty:** teho $P$ kuidun lopussa milliwatteina
**Periaate:** Kuitu on koko matkalta samanlaista, joten vaimennus lasketaan kaavalla $A = aL$. Sitten vaimennuksen määritelmästä ratkaistaan teho $P$.
**Kaava:** $$\begin{aligned} A &= aL \\ A &= 10\,\text{dB} \cdot \lg\frac{P_0}{P} \\ \lg\frac{P_0}{P} &= \frac{A}{10\,\text{dB}} \\ \frac{P_0}{P} &= 10^{A / (10\,\text{dB})} \\ P &= P_0 \cdot 10^{-A / (10\,\text{dB})} \end{aligned}$$
**Muunnokset:** Ei tarvita: teho pysyy milliwatteina, koska suhteella $P : P_0$ ei ole yksikköä.
**Sijoitus:** $A = 0{,}20\,\tfrac{\text{dB}}{\text{km}} \cdot 45\,\text{km} = 9{,}0\,\text{dB}$, joten $P = 4{,}0\,\text{mW} \cdot 10^{-9{,}0 / 10} = 4{,}0\,\text{mW} \cdot 0{,}1259 = 0{,}5036\,\text{mW}$
**Vastaus:** $0{,}50\,\text{mW}$, kaksi merkitsevää numeroa kuten lähtötiedot.
**Järkevyys:** Vaimennus $9{,}0\,\text{dB}$ on noin kolme kertaa $3\,\text{dB}$. Teho puolittuu siis kolme kertaa: $4{,}0\,\text{mW} : 8 = 0{,}50\,\text{mW}$, kuten tuloksessa. Teho ei ole pienentynyt kymmenesosaan, koska $9\,\text{dB}$ on vähemmän kuin $10\,\text{dB}$.

## fy7-16-L1-08
**Annettu:** vaimennuskerroin $a = 0{,}20\,\text{dB/km}$, teho puolittuu eli $P_0 : P = 2$
**Kysytty:** matka $L$ kilometreinä, jonka kuluessa teho puolittuu
**Periaate:** Puolittuminen tarkoittaa, että tehojen suhde on $2$. Siitä saadaan vaimennus desibeleinä. Kuitu on koko matkalta samanlaista, joten vaimennus on $A = aL$. Siitä ratkaistaan matka.
**Kaava:** $$\begin{aligned} A &= 10\,\text{dB} \cdot \lg\frac{P_0}{P} \\ A &= aL \\ L &= \frac{A}{a} \end{aligned}$$
**Muunnokset:** Ei tarvita: vaimennus on desibeleinä ja vaimennuskerroin desibelejä kilometriä kohti.
**Sijoitus:** $A = 10\,\text{dB} \cdot \lg 2 = 3{,}010\,\text{dB}$, joten $L = \dfrac{3{,}010\,\text{dB}}{0{,}20\,\text{dB/km}} = 15{,}05\,\text{km}$
**Vastaus:** $15\,\text{km}$, kaksi merkitsevää numeroa kuten vaimennuskerroin $0{,}20\,\text{dB/km}$.
**Järkevyys:** Puolittuminen vastaa noin $3\,\text{dB}$:ä, ja kuitu vaimentaa $0{,}20\,\text{dB}$ kilometrillä, joten $3 : 0{,}2 = 15$ kilometriä. Teho puolittuu noin $15\,\text{km}$:n välein, joten $45\,\text{km}$:n matkalla se puolittuu kolme kertaa.

## fy7-16-L2-05
**Annettu:** taulukon mittauspisteet $(d;\ \eta)$, rajaksi $\eta = 50\,\%$
**Kysytty:** etäisyys $d$, jolla hyötysuhde laskee arvoon $50\,\%$, millimetreinä
**Periaate:** Kun etäisyys kasvaa, vastaanotinkäämin läpi kulkee vähemmän vuota, ja hyötysuhde laskee. Raja $50\,\%$ on mittausten $58\,\%$ ja $44\,\%$ välissä. Etäisyys saadaan siis kuvaajasta tai lineaarisella interpoloinnilla näiden kahden pisteen välillä. Interpolointi tarkoittaa arvon laskemista kahden mittauspisteen väliltä suoran avulla.
**Kuvaajan lukeminen:** Piirrä pisteet $(3;\ 81)$, $(6;\ 73)$, $(10;\ 58)$, $(15;\ 44)$, $(20;\ 31)$ ja $(25;\ 22)$ ja yhdistä ne sujuvalla käyrällä. Vedä vaakasuora viiva korkeudelle $50\,\%$. Käyrä leikkaa sen pisteiden $d = 10\,\text{mm}$ ja $d = 15\,\text{mm}$ välissä, vähän yli puolivälin eli yli $12{,}5\,\text{mm}$.
**Kaava:** $d = d_1 + (d_2 - d_1) \cdot \dfrac{\eta_1 - 50\,\%}{\eta_1 - \eta_2}$, missä $(d_1;\ \eta_1)$ ja $(d_2;\ \eta_2)$ ovat rajan ympärillä olevat mittauspisteet
**Muunnokset:** Ei tarvita: etäisyydet ovat millimetreinä ja hyötysuhteet prosentteina, ja yksiköt supistuvat suhteessa.
**Sijoitus:** $d = 10\,\text{mm} + 5\,\text{mm} \cdot \dfrac{58\,\% - 50\,\%}{58\,\% - 44\,\%} = 10\,\text{mm} + 5\,\text{mm} \cdot 0{,}571 = 12{,}86\,\text{mm}$
**Vastaus:** $13\,\text{mm}$, kaksi merkitsevää numeroa. Mittaus on tehty noin millimetrin tarkkuudella, joten kuvaajasta luettu arvo $12$–$13\,\text{mm}$ on yhtä hyvä. Sujuva käyrä kulkee suoraa väliä hieman alempana.
**Järkevyys:** Hyötysuhde $50\,\%$ on lähempänä arvoa $44\,\%$ kuin arvoa $58\,\%$ (eroa $6$ ja $8$ prosenttiyksikköä). Tulos on siis vähän yli puolivälin eli yli $12{,}5\,\text{mm}$, kuten pitää. Hyötysuhde laskee jokaisella välillä, mikä sopii siihen, että vuo heikkenee etäisyyden kasvaessa.

## fy7-16-L2-06
**Annettu:** alkuteho $P_0 = 800\,\mu\text{W}$, taulukon pituudet $L$ ja tehot $P$
**Kysytty:** vaimennuskerroin $a$ yksikössä $\text{dB/km}$
**Periaate:** Kuitu on koko matkalta samanlaista, joten vaimennus kasvaa samassa suhteessa kuin pituus: $A = aL$. Kun $A$ piirretään pituuden $L$ funktiona, pisteet ovat origon kautta kulkevalla suoralla. Suoran kulmakerroin on $a$. Suora kulkee origon kautta, koska nollan pituisella kuidulla ei ole vaimennusta.
**Kuvaajan lukeminen:** Vaimennukset ovat $A = 2{,}15;\ 3{,}89;\ 6{,}11;\ 7{,}93;\ 10{,}05\,\text{dB}$ pituuksilla $10;\ 20;\ 30;\ 40;\ 50\,\text{km}$. Oikeissa mittauksissa pisteet eivät ole tarkalleen samalla suoralla, joten suora piirretään pisteiden lomaan. Sovitettu suora kulkee pisteiden $(0;\ 0)$ ja $(50;\ 10{,}0)$ kautta.
**Kaava:** $$\begin{aligned} A &= 10\,\text{dB} \cdot \lg\frac{P_0}{P} \\ A &= aL \\ a &= \frac{A}{L} \\ &= \frac{\Delta A}{\Delta L} \end{aligned}$$
**Muunnokset:** Ei tarvita: tehot ovat mikrowatteina ja niiden suhde on yksikötön.
**Sijoitus:** Esimerkiksi pituudella $10\,\text{km}$: $A = 10\,\text{dB} \cdot \lg \dfrac{800\,\mu\text{W}}{488\,\mu\text{W}} = 2{,}15\,\text{dB}$. Kulmakerroin $a = \dfrac{10{,}0\,\text{dB} - 0}{50\,\text{km} - 0} = 0{,}200\,\text{dB/km}$. Pienimmän neliösumman menetelmä, joka sovittaa suoran pisteisiin mahdollisimman hyvin, antaa origon kautta kulkevalle suoralle kulmakertoimen $0{,}2003\,\text{dB/km}$.
**Vastaus:** $0{,}20\,\text{dB/km}$, kaksi merkitsevää numeroa. Teho on mitattu kolmella merkitsevällä numerolla, mutta pisteiden hajonta rajoittaa tulosta.
**Järkevyys:** Yksittäisten pisteiden suhteet $A : L$ ovat välillä $0{,}194$–$0{,}215\,\text{dB/km}$, joten $0{,}20\,\text{dB/km}$ on niiden keskellä. Arvo on tyypillinen tietoliikennekuidulle, sillä sen vaimennuskerroin on noin $0{,}2\,\text{dB/km}$.

## fy7-16-L2-07
**Annettu:** vaimennus $A = 20\,\text{dB}$; opiskelijan väite: teho pienenee $20\,\%$ ja perille saapuu $80\,\%$
**Kysytty:** a) opiskelijan päättelyn virhe; b) perille saapuva osuus lähetetystä tehosta prosentteina
**Periaate:** Desibeli ei ole prosentti vaan logaritminen yksikkö. Vaimennus $A = 10\,\text{dB} \cdot \lg \dfrac{P_0}{P}$ kertoo tehojen suhteen kymmenpotenssina. Jokainen $10\,\text{dB}$ pienentää tehon kymmenesosaan. Siksi $20\,\text{dB}$ tarkoittaa, että teho pienenee kymmenesosan kymmenesosaan.
**Kaava:** $$\begin{aligned} A &= 10\,\text{dB} \cdot \lg\frac{P_0}{P} \\ \lg\frac{P_0}{P} &= \frac{A}{10\,\text{dB}} \\ \frac{P_0}{P} &= 10^{A / (10\,\text{dB})} \\ \frac{P}{P_0} &= 10^{-A / (10\,\text{dB})} \end{aligned}$$
**Muunnokset:** Lopuksi suhde kerrotaan sadalla, jolloin saadaan prosentit.
**Sijoitus:** $\dfrac{P}{P_0} = 10^{-20\,\text{dB} / (10\,\text{dB})} = 10^{-2} = 0{,}010$, joten perille saapuu $0{,}010 \cdot 100\,\% = 1{,}0\,\%$
**Vastaus:** a) Virhe on se, että desibelit tulkittiin prosenteiksi. Desibelit lasketaan yhteen, mutta tehojen suhteet kerrotaan: kaksi $10\,\text{dB}$:n osaa pienentää tehon kymmenesosan kymmenesosaan. b) Perille saapuu $1{,}0\,\%$ lähetetystä tehosta. Opiskelijan arvo $80\,\%$ vastaisi vaimennusta vain noin $1\,\text{dB}$.
**Järkevyys:** Vaimennus $20\,\text{dB}$ on $2 \cdot 10\,\text{dB}$, joten teho on $\tfrac{1}{10} \cdot \tfrac{1}{10} = \tfrac{1}{100}$ eli $1\,\%$. Tarkistetaan opiskelijan arvo: $10\,\text{dB} \cdot \lg \dfrac{1}{0{,}80} = 0{,}97\,\text{dB}$. Arvo $80\,\%$ vastaisi siis noin $1\,\text{dB}$:n vaimennusta eikä $20\,\text{dB}$:ä.

## fy7-16-L2-08
**Kysytty:** valopulssin edestakaisen kulkuajan $t$ suuruusluokka $1200\,\text{km}$:n kuituyhteydessä.
**Periaate:** Valo etenee kuidun ytimessä nopeudella $v = c : n$. Valo kulkee lähes akselin suuntaisesti, joten sen kulkema matka on käytännössä kuidun pituus. Edestakaisin kuljettu matka on kaksi kertaa yhteyden pituus. Aika on matka jaettuna nopeudella. Pituus muutetaan ensin metreiksi, jotta yksiköt sopivat yhteen nopeuden kanssa.
**Mallivastaus:** Valon nopeus kuidussa ja edestakainen matka:

$$\begin{aligned}
&v = \frac{3{,}00 \cdot 10^8\,\text{m/s}}{1{,}47} \\
&v = 2{,}04 \cdot 10^8\,\text{m/s} \\[6pt]
&s = 2 \cdot 1{,}2 \cdot 10^6\,\text{m} \\
&s = 2{,}4 \cdot 10^6\,\text{m}
\end{aligned}$$

Kulkuaika:

$$\begin{aligned}
&t = \frac{s}{v} = \frac{2{,}4 \cdot 10^6\,\text{m}}{2{,}04 \cdot 10^8\,\text{m/s}} \\
&t = 0{,}0118\,\text{s}
\end{aligned}$$

Edestakainen kulkuaika on noin $12\,\text{ms}$ eli kymmenen millisekunnin suuruusluokkaa. Tarkistus: jokainen kilometri viivästyttää signaalia noin $4{,}9\,\mu\text{s}$, ja $2400 \cdot 4{,}9\,\mu\text{s} \approx 11{,}8\,\text{ms}$.

Väärät suuruusluokat syntyvät yksikkövirheistä. Jos pituus sijoitetaan kilometrien lukuarvona, tulos on tuhat kertaa liian pieni, noin $12\,\mu\text{s}$. Jos $1200\,\text{km}$ kirjoitetaan muotoon $1{,}2 \cdot 10^5\,\text{m}$, tulos on kymmenen kertaa liian pieni. Jos nopeudeksi otetaan $300\,000$ eli nopeus kilometreinä sekunnissa ja pituus on metreinä, tulos on tuhat kertaa liian suuri, noin $12\,\text{s}$.

## fy7-16-L3-04
**Annettu:** $N = 15$, $f = 130\,\text{kHz}$, taulukon $d$ ja $e_0$, latauksen raja $e_0 = 1{,}0\,\text{V}$, uusi taajuus $f' = 100\,\text{kHz}$ ja sama vuo
**Kysytty:** suurin etäisyys $d$ millimetreinä, jolla lataus toimii taajuudella $100\,\text{kHz}$
**Periaate:** Vuo vaihtelee sinimuotoisesti, joten $e_0 = N \cdot 2\pi f \cdot \Phi_0$. Taulukon jännitteistä lasketaan vuo jokaisella etäisyydellä. Jännite $1{,}0\,\text{V}$ vaatii taajuudella $100\,\text{kHz}$ tietyn vuon. Etäisyys saadaan interpoloimalla.
**Kaava:** $$\begin{aligned} e_0 &= N \cdot 2\pi f \cdot \Phi_0 \\ \Phi_0 &= \frac{e_0}{N \cdot 2\pi f} \\ \Phi_\text{min} &= \frac{1{,}0\,\text{V}}{N \cdot 2\pi f'} \\ d &= d_1 + (d_2 - d_1) \cdot \frac{\Phi_1 - \Phi_\text{min}}{\Phi_1 - \Phi_2} \end{aligned}$$
**Muunnokset:** $f = 1{,}30 \cdot 10^{5}\,\text{Hz}$, $f' = 1{,}00 \cdot 10^{5}\,\text{Hz}$ ja $1\,\text{Wb} = 10^{6}\,\mu\text{Wb}$.
**Sijoitus:** a) Jakajaksi tulee $15 \cdot 2\pi \cdot 1{,}30 \cdot 10^{5}\,\text{Hz} = 1{,}225 \cdot 10^{7}\,\text{Hz}$, joten vuot ovat $0{,}377;\ 0{,}221;\ 0{,}124;\ 0{,}0677;\ 0{,}0384\,\mu\text{Wb}$ etäisyyksillä $4;\ 8;\ 12;\ 16;\ 20\,\text{mm}$.
b) $\Phi_{\min} = \dfrac{1{,}0\,\text{V}}{15 \cdot 2\pi \cdot 1{,}00 \cdot 10^{5}\,\text{Hz}} = 0{,}1061\,\mu\text{Wb}$ on vuoarvojen $0{,}1241\,\mu\text{Wb}$ ($12\,\text{mm}$) ja $0{,}0677\,\mu\text{Wb}$ ($16\,\text{mm}$) välissä: $$\begin{aligned} d &= 12\,\text{mm} \\ &+ 4\,\text{mm} \cdot \dfrac{0{,}1241 - 0{,}1061}{0{,}1241 - 0{,}0677} \\ &= 13{,}28\,\text{mm} \end{aligned}$$
**Vastaus:** $13\,\text{mm}$, kaksi merkitsevää numeroa. Interpolointi on arvio, koska vuo ei pienene lineaarisesti.

c) Sama vuo muuttuu taajuudella $100\,\text{kHz}$ hitaammin kuin taajuudella $130\,\text{kHz}$, joten indusoituva jännite on pienempi. Raja $1{,}0\,\text{V}$ ylittyy vain suuremmalla vuolla eli lähempänä laturia. Etäisyyden saisi takaisin lisäämällä vastaanotinkäämin kierroksia, koska jännite on suoraan verrannollinen kierrosten lukumäärään.
**Järkevyys:** Raja-arvo $0{,}1061\,\mu\text{Wb}$ on pienempi kuin vuo etäisyydellä $12\,\text{mm}$ mutta suurempi kuin etäisyydellä $16\,\text{mm}$. Siksi $13{,}3\,\text{mm}$ on näiden välissä. Taajuudella $130\,\text{kHz}$ raja-arvo olisi $0{,}0816\,\mu\text{Wb}$ ja etäisyys noin $15{,}0\,\text{mm}$. Taajuuden lasku lyhentää siis toimintaetäisyyttä, kuten c-kohdassa. Kierrosten lisäys $15$:stä $20$:een kasvattaisi jännitettä kertoimella $1{,}33$ ja korvaisi taajuuden laskun kertoimella $1{,}30$.

## fy7-16-L3-05
**Annettu:** $f = 30\,\text{kHz}$, $B_0 = 3{,}0\,\text{mT}$, $r = 9{,}0\,\text{cm}$, $R_\text{A} = 0{,}040\,\Omega$, $R_\text{B} = 0{,}050\,\Omega$, $R_\text{C} = 0{,}080\,\Omega$, kenttä homogeeninen ja kohtisuorassa pohjaa vastaan
**Kysytty:** taajuus $f_\text{C}$ kilohertseinä, jolla kattilan C pohja lämpenee samalla teholla kuin kattilan A pohja taajuudella $30\,\text{kHz}$
**Periaate:** Silmukan vuo $\Phi = BA$ vaihtelee sinimuotoisesti, joten huippujännite on $e_0 = 2\pi f \cdot \Phi_0$. Teho on $P = U^2 : R$, kun $U = e_0 : \sqrt{2}$ on tehollinen jännite. Huippujännite on suoraan verrannollinen taajuuteen. Siksi teho on suoraan verrannollinen taajuuden neliöön ja kääntäen verrannollinen resistanssiin.
**Kaava:** $$\begin{aligned} \Phi_0 &= B_0 \cdot \pi r^2 \\ e_0 &= 2\pi f \cdot \Phi_0 \\ P &= \frac{e_0^2}{2R} \\ &= \frac{(2\pi f \cdot \Phi_0)^2}{2R} \\ &\propto \frac{f^2}{R} \\ \frac{f_\text{C}^2}{R_\text{C}} &= \frac{f^2}{R_\text{A}} \\ f_\text{C}^2 &= f^2 \cdot \frac{R_\text{C}}{R_\text{A}} \\ f_\text{C} &= f \cdot \sqrt{\frac{R_\text{C}}{R_\text{A}}} \end{aligned}$$
**Muunnokset:** $f = 3{,}0 \cdot 10^{4}\,\text{Hz}$, $B_0 = 3{,}0 \cdot 10^{-3}\,\text{T}$, $r = 0{,}090\,\text{m}$ ja $1\,\text{kW} = 1000\,\text{W}$.
**Sijoitus:** a) $\Phi_0 = 3{,}0 \cdot 10^{-3}\,\text{T} \cdot \pi \cdot (0{,}090\,\text{m})^2 = 7{,}63 \cdot 10^{-5}\,\text{Wb}$ ja $$\begin{aligned} e_0 &= 2\pi \cdot 3{,}0 \cdot 10^{4}\,\text{Hz} \\ &\cdot 7{,}63 \cdot 10^{-5}\,\text{Wb} \\ &= 14{,}39\,\text{V} \end{aligned}$$. Tehot $P = \dfrac{(14{,}39\,\text{V})^2}{2R}$ ovat kattilalle A $2{,}59\,\text{kW}$, B $2{,}07\,\text{kW}$ ja C $1{,}29\,\text{kW}$.
b) $f_\text{C} = 30\,\text{kHz} \cdot \sqrt{\dfrac{0{,}080\,\Omega}{0{,}040\,\Omega}} = 30\,\text{kHz} \cdot \sqrt{2} = 42{,}43\,\text{kHz}$
**Vastaus:** $42\,\text{kHz}$, kaksi merkitsevää numeroa kuten lähtötiedot. Kattilan C resistanssi on kaksinkertainen, joten sen teho on puolet. Taajuuden nosto kasvattaa vuon muutosnopeutta ja jännitettä, ja teho kasvaa taajuuden neliössä.

c) Pyörrevirran oma magneettikenttä jätettiin huomiotta.

Lenzin lain mukaan se vastustaa vuon muutosta, joten todellinen virta ja teho ovat mallin antamaa pienemmät. Hyvin sähköä johtavassa pohjassa (alumiini, kupari) pyörrevirran oma kenttä kumoaa suuren osan vuosta, joten malli ei päde niille. Teräksen ferromagnetismi taas lisää lämpenemistä.
**Järkevyys:** Tehojen suhde $2{,}59\,\text{kW} : 1{,}29\,\text{kW} = 2{,}0$ vastaa resistanssien suhdetta $0{,}080 : 0{,}040 = 2{,}0$. Taajuuden nosto kertoimella $\sqrt{2} = 1{,}414$ kasvattaa tehon kertoimella $1{,}414^2 = 2{,}0$, joten kattilan C teho taajuudella $42{,}4\,\text{kHz}$ on $1{,}29\,\text{kW} \cdot 2{,}0 = 2{,}59\,\text{kW}$.

## fy7-16-L2-09
**Annettu:** $e_0 = 4{,}2\,\text{V}$ etäisyydellä $3\,\text{mm}$, taajuus, kierrosluku ja lähetinkäämin virta eivät muutu, kuvasta luettavat viivamäärät
**Kysytty:** jännitteen huippuarvo $e_0'$ etäisyydellä $6\,\text{mm}$ voltteina
**Periaate:** Jännitteen huippuarvo on $e_0 = N \cdot 2\pi f \cdot \Phi_0$. Kun $N$ ja $f$ pysyvät samoina, $e_0$ on verrannollinen vuohon $\Phi_0$. Kuvan kenttäviivat on piirretty yhtä suurin vuoaskelin. Siksi vastaanotinkäämin läpi kulkevien viivojen määrä $n$ on verrannollinen vuohon ja jännitteeseen.
**Kuvaajan lukeminen:** Lasketaan tummat viivat, jotka kulkevat vastaanotinkäämin läpi. Vasemmalla ($3\,\text{mm}$) niitä on $6$. Oikealla ($6\,\text{mm}$) niitä on $4$. Nämä luvut ovat käämin keskilinjan yhdeltä puolelta. Jos lasket molemmat puolet, saat $12$ ja $8$. Suhde on sama.
**Kaava:** $$\begin{aligned} e_0 &= N \cdot 2\pi f \cdot \Phi_0 \\ e_0' &= N \cdot 2\pi f \cdot \Phi_0' \\ \frac{e_0'}{e_0} &= \frac{\Phi_0'}{\Phi_0} \\ &= \frac{n'}{n} \\ e_0' &= e_0 \cdot \frac{n'}{n} \end{aligned}$$
**Muunnokset:** Ei tarvita: viivamäärien suhteella ei ole yksikköä, ja jännite pysyy voltteina.
**Sijoitus:** $e_0' = 4{,}2\,\text{V} \cdot \dfrac{4}{6} = 2{,}8\,\text{V}$
**Vastaus:** $2{,}8\,\text{V}$, kaksi merkitsevää numeroa kuten annettu jännite. Viivojen laskeminen on karkeaa, joten arvo on suuntaa antava.
**Järkevyys:** Puhelin on kauempana ja vuo on pienempi, joten jännite pienenee: $2{,}8\,\text{V}$ on pienempi kuin $4{,}2\,\text{V}$. Vuo pienenee kolmanneksella jo $3\,\text{mm}$:n lisämatkalla. Se sopii simulaatioon. Käämit ovat yhtä suuret, ja niiden säde on $20\,\text{mm}$. Silloin mallin mukaan jännite on $3\,\text{mm}$:n etäisyydellä $4{,}40\,\text{V}$ ja $6\,\text{mm}$:n etäisyydellä $2{,}95\,\text{V}$.

## fy7-16-L2-10
**Annettu:** kuvaajan käyrä $P : P_0$ pituuden $L$ funktiona, uuden kuidun pituus $L = 70\,\text{km}$
**Kysytty:** vaimennuskerroin $a$ ja teho $P : P_0$ prosentteina pituudella $70\,\text{km}$
**Periaate:** Kuitu on koko matkalta samanlaista, joten $A = aL$. Vaimennus kertoo tehon suhteen: $A = 10\,\text{dB} \cdot \lg \dfrac{P_0}{P}$. Kun teho on puolittunut, $P_0 : P = 2$. Silloin vaimennus tiedetään ilman tehojen lukuarvoja. Vaimennuskerroin saadaan, kun vaimennus jaetaan puolittumiseen tarvittavalla pituudella.
**Kuvaajan lukeminen:** Vedä vaakasuora viiva korkeudelle $50\,\%$. Mene viivan ja käyrän leikkauspisteestä suoraan alas vaaka-akselille. Kohta on $L_{1/2} = 10\,\text{km}$. Kuvaaja päättyy $40\,\text{km}$:iin, joten kysytty pituus $70\,\text{km}$ lasketaan vaimennuskertoimella eikä lueta kuvaajasta.
**Kaava:** $$\begin{aligned} A &= 10\,\text{dB} \cdot \lg\frac{P_0}{P} \\ A &= aL \\ a &= \frac{A_{1/2}}{L_{1/2}} \\ &= \frac{10\,\text{dB} \cdot \lg 2}{L_{1/2}} \\ \frac{P}{P_0} &= 10^{-A / (10\,\text{dB})} \end{aligned}$$
**Muunnokset:** Ei tarvita: pituudet ovat kilometreinä, ja vaimennuskerroin lasketaan yksikössä $\text{dB/km}$.
**Sijoitus:** $a = \dfrac{10\,\text{dB} \cdot 0{,}301}{10\,\text{km}} = 0{,}301\,\text{dB/km}$. Pituudella $70\,\text{km}$: $A = 0{,}301\,\text{dB/km} \cdot 70\,\text{km} = 21{,}07\,\text{dB}$ ja $\dfrac{P}{P_0} = 10^{-21{,}07 / 10} = 0{,}00782 = 0{,}78\,\%$.
**Vastaus:** $0{,}78\,\%$, kaksi merkitsevää numeroa. Vaimennuskerroin on noin $0{,}30\,\text{dB/km}$.
**Järkevyys:** Pituus $70\,\text{km}$ on $7$ puolittumismatkaa, joten teho on $0{,}5^{7} = 0{,}0078$ eli $0{,}78\,\%$. Kuvaaja päättyy $40\,\text{km}$:iin, jossa on jäljellä noin $6\,\%$, joten pienempi arvo $70\,\text{km}$:n kohdalla on oikein.

## fy7-16-L1-09
**Kysytty:** miten jännite syntyy ilman johdinta
**Periaate:** Muuttuva magneettivuo indusoi eli synnyttää johdinsilmukkaan jännitteen.
**Mallivastaus:** Lähetinkäämissä kulkee vaihtovirta, joka synnyttää vaihtuvan magneettikentän. Osa kentän vuosta kulkee vastaanotinkäämin läpi. Koska vuo muuttuu koko ajan, vastaanotinkäämiin indusoituu vaihtojännite.

## fy7-16-L2-11
**Kysytty:** mitä tasavirralla toimiva kela tekee kattilan pohjalle
**Periaate:** Induktiossa jännite syntyy, kun vuo muuttuu. Pyörrevirrat muuttavat sähköenergiaa pohjan sisäenergiaksi.
**Mallivastaus:** Tasaisen tasavirran magneettikenttä ja vuo pysyvät vakioina. Pohjaan ei indusoidu jännitettä eikä synny pyörrevirtoja, joten pohja ei lämpene induktiolla. Siksi liesi käyttää nopeasti vaihtuvaa virtaa.

## fy7-16-L1-10
**Kysytty:** miksi lataus heikkenee, kun puhelin siirretään sivuun
**Periaate:** Vastaanotinkäämin jännitteen huippuarvo on $e_0 = N \cdot 2\pi f \cdot \Phi_0$. Kun $N$ ja $f$ pysyvät samoina, jännite riippuu vuon huippuarvosta $\Phi_0$.
**Mallivastaus:** Lähetinkäämin kenttä on voimakkain lähetinkäämin kohdalla. Kun vain osa vastaanotinkäämistä on sen kohdalla, vastaanotinkäämin läpi kulkeva vuo on pienempi. Silloin $\Phi_0$ ja sen mukana jännite $e_0$ pienenevät.

## fy7-16-L2-12
**Annettu:** $N = 12$, $f = 130\,\text{kHz}$, $\Phi_0 = 0{,}090\,\mu\text{Wb}$ etäisyydellä $16\,\text{mm}$ (etäisyydellä $4{,}0\,\text{mm}$ $0{,}60\,\mu\text{Wb}$), raja $1{,}0\,\text{V}$
**Kysytty:** jännitteen huippuarvo $e_0$ etäisyydellä $16\,\text{mm}$, latautuminen ja selitys
**Periaate:** Muuttuva vuo indusoi eli synnyttää jännitteen vastaanotinkäämiin. Kun vuo vaihtelee sinimuotoisesti, jännitteen huippuarvo on verrannollinen vuon huippuarvoon.
**Kaava:** $e_0 = N \cdot 2\pi f \cdot \Phi_0$
**Muunnokset:** $f = 1{,}30 \cdot 10^{5}\,\text{Hz}$, $\Phi_0 = 9{,}0 \cdot 10^{-8}\,\text{Wb}$
**Sijoitus:** $e_0 = 12 \cdot 2\pi \cdot 1{,}30 \cdot 10^{5}\,\text{Hz} \cdot 9{,}0 \cdot 10^{-8}\,\text{Wb} = 0{,}882\,\text{V}$
**Vastaus:** $e_0 \approx 0{,}88\,\text{V}$. Puhelin ei lataudu, koska jännite on alle $1{,}0\,\text{V}$. Kauempana vastaanotinkäämin läpi kulkee harvempia kenttäviivoja, joten vuo ja jännite ovat pienemmät.
**Järkevyys:** Vuo $16\,\text{mm}$:n päässä on $15\,\%$ vuosta $4{,}0\,\text{mm}$:n päässä. Jännitteen pitää siis olla $15\,\%$ jännitteestä, joka saadaan $4{,}0\,\text{mm}$:n päässä ($5{,}9\,\text{V}$), eli noin $0{,}88\,\text{V}$.
