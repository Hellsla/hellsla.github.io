## fy9-moderni-s1

### a)
**Annettu:** cesiumin järjestysluku $55$, bariumin $56$, massaluku $137$, gammafotonin energia $E = 662\,\text{keV}$, $h = 6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s}$, $c = 2{,}998 \cdot 10^{8}\,\text{m/s}$
**Kysytty:** hajoamisen ja purkautumisen yhtälöt sekä gammafotonin aallonpituus $\lambda$
**Periaate:** Beeta miinus -hajoamisessa ytimen neutroni muuttuu protoniksi. Siksi järjestysluku kasvaa yhdellä, ja massaluku säilyy. Ydin lähettää elektronin ja antineutriinon. Virittyneellä ytimellä on ylimääräistä energiaa. Se purkautuu ja lähettää gammafotonin. Silloin järjestysluku ja massaluku eivät muutu (luku *Atomiydin ja radioaktiivinen hajoaminen*). Gammafotoni on fotoni kuten valo. Sen energia ja aallonpituus liittyvät toisiinsa (luku *Valosähköinen ilmiö ja fotoni*).
**Kaava:** ${}^{137}_{55}\text{Cs} \to {}^{137}_{56}\text{Ba}^{\ast} + {}^{0}_{-1}\text{e} + \bar{\nu}$ ja ${}^{137}_{56}\text{Ba}^{\ast} \to {}^{137}_{56}\text{Ba} + \gamma$; $E = \dfrac{hc}{\lambda}$, joten $\lambda = \dfrac{hc}{E}$
**Muunnokset:** $$
\begin{aligned}
&662\,\text{keV} \\
&= 662 \cdot 1000 \cdot 1{,}602 \cdot 10^{-19}\,\text{J} \\
&= 1{,}0605 \cdot 10^{-13}\,\text{J}
\end{aligned}
$$ ja lopuksi $1\,\text{pm} = 10^{-12}\,\text{m}$
**Sijoitus:** $\lambda = \dfrac{6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s} \cdot 2{,}998 \cdot 10^{8}\,\text{m/s}}{1{,}0605 \cdot 10^{-13}\,\text{J}} = 1{,}873 \cdot 10^{-12}\,\text{m} = 1{,}873\,\text{pm}$
**Vastaus:** Yhtälöt ovat yllä. Gammafotonin aallonpituus on $\lambda \approx 1{,}87\,\text{pm}$. Vastauksessa on kolme merkitsevää numeroa kuten energiassa $662\,\text{keV}$.
**Järkevyys:** Molemmissa yhtälöissä massaluvut ($137 = 137 + 0$) ja varausluvut ($55 = 56 - 1$) säilyvät. Aallonpituus on noin sata kertaa pienempi kuin atomin halkaisija. Näin pitää olla gammasäteilyllä. Näkyvän valon fotoni on noin $2\,\text{eV}$, ja sen aallonpituus on noin $600\,\text{nm}$. Energia $662\,000\,\text{eV}$ on noin $330\,000$-kertainen.

### b)
**Annettu:** $A_0 = 2400\,\tfrac{\text{Bq}}{\text{kg}}$ vuonna 1990, puoliintumisaika $T_{1/2} = 30{,}1\,\text{a}$, aikaa $t = 2026 - 1990 = 36\,\text{a}$
**Kysytty:** pitoisuus $A$ vuonna 2026
**Periaate:** Sienissä on valtava määrä cesiumytimiä. Jokainen ydin hajoaa samalla todennäköisyydellä. Siksi jäljellä olevien ytimien määrä ja aktiivisuus puolittuvat jokaisessa puoliintumisajassa (luku *Hajoamislaki ja puoliintumisaika*). Oletuksen mukaan cesiumia ei poistu muulla tavalla, eikä sitä tule lisää.
**Kaava:** $A = A_0 \left(\tfrac{1}{2}\right)^{t/T_{1/2}}$
**Muunnokset:** Ajat ovat samassa yksikössä, joten muunnoksia ei tarvita.
**Sijoitus:** $\dfrac{t}{T_{1/2}} = \dfrac{36\,\text{a}}{30{,}1\,\text{a}} = 1{,}196$, joten $A = 2400\,\tfrac{\text{Bq}}{\text{kg}} \cdot 0{,}5^{1{,}196} = 1047{,}6\,\tfrac{\text{Bq}}{\text{kg}}$
**Vastaus:** $$
A \approx 1050\,\tfrac{\text{Bq}}{\text{kg}} = 1{,}05 \cdot 10^{3}\,\tfrac{\text{Bq}}{\text{kg}}
$$. Vastauksessa on kolme merkitsevää numeroa kuten puoliintumisajassa.
**Järkevyys:** Aikaa on kulunut vähän yli yksi puoliintumisaika. Siksi pitoisuuden on oltava vähän alle puolet alkuperäisestä eli vähän alle $1200\,\tfrac{\text{Bq}}{\text{kg}}$. Tulos sopii tähän.

### c)
**Annettu:** pitoisuus $1047{,}6\,\tfrac{\text{Bq}}{\text{kg}}$ (b-kohta), syöty massa $m = 5{,}0\,\text{kg}$, annoskerroin $1{,}3 \cdot 10^{-8}\,\tfrac{\text{Sv}}{\text{Bq}}$, keskimääräinen vuosiannos $H_\text{v} = 5{,}9\,\text{mSv}$
**Kysytty:** efektiivinen annos $H$ ja sen osuus keskimääräisestä vuosiannoksesta
**Periaate:** Annoskerroin kertoo, kuinka suuren efektiivisen annoksen yksi becquerel aiheuttaa, kun se on joutunut elimistöön. Annos kertyy ennen kuin cesium poistuu elimistöstä. Syötyjen becquerelien määrä on pitoisuus kertaa massa (luku *Säteilyannos ja säteilyturvallisuus Suomessa*).
**Kaava:** $H = A_m \cdot m \cdot k_\text{annos}$, missä $A_m$ on pitoisuus ja $k_\text{annos}$ annoskerroin, ja osuus $= \dfrac{H}{H_\text{v}} = \dfrac{A_m \cdot m \cdot k_\text{annos}}{H_\text{v}}$
**Muunnokset:** Lopuksi $1\,\text{Sv} = 1000\,\text{mSv}$.
**Sijoitus:** Sienestäjä syö $1047{,}6\,\tfrac{\text{Bq}}{\text{kg}} \cdot 5{,}0\,\text{kg} = 5238\,\text{Bq}$, joten $H = 5238\,\text{Bq} \cdot 1{,}3 \cdot 10^{-8}\,\tfrac{\text{Sv}}{\text{Bq}} = 6{,}81 \cdot 10^{-5}\,\text{Sv} = 6{,}81 \cdot 10^{-5} \cdot 1000\,\text{mSv} = 0{,}0681\,\text{mSv}$. Osuus on $0{,}0681\,\text{mSv} : 5{,}9\,\text{mSv} = 0{,}0115 = 1{,}15\,\%$.
**Vastaus:** Sienestäjä saa sienistä noin $0{,}068\,\text{mSv}$:n annoksen. Vastauksessa on kaksi merkitsevää numeroa kuten massassa $5{,}0\,\text{kg}$ ja annoskertoimessa. Annos on noin $1\,\%$ suomalaisen keskimääräisestä vuosiannoksesta.
**Järkevyys:** Annos on noin seitsemän hammasröntgenkuvan annos. Yhden kuvan annos on noin $0{,}01\,\text{mSv}$. Annos on pieni verrattuna radoniin, jonka osuus on keskimäärin noin $4\,\text{mSv}$. Tämä sopii siihen, että sienet ovat Suomessa vain pieni annoksen lähde.

### d)
**Annettu:** pitoisuus $A = 1047{,}6\,\text{Bq}$ yhdessä kilogrammassa (b-kohta), $T_{1/2} = 30{,}1\,\text{a}$, $1\,\text{a} = 3{,}156 \cdot 10^{7}\,\text{s}$, atomin massa $m_\text{a} = 137\,\text{u}$, $1\,\text{u} = 1{,}66 \cdot 10^{-27}\,\text{kg}$
**Kysytty:** cesium-137-ytimien lukumäärä $N$ ja niiden massa $m$
**Periaate:** Aktiivisuus on hajoamisvakion ja jäljellä olevien ytimien lukumäärän tulo. Hajoamisvakio saadaan puoliintumisajasta (luku *Hajoamislaki ja puoliintumisaika*). Becquerel on yksi hajoaminen sekunnissa. Siksi puoliintumisaika muunnetaan sekunneiksi.
**Kaava:** $A = \lambda N$ ja $\lambda = \dfrac{\ln 2}{T_{1/2}}$, joten $N = \dfrac{A\,T_{1/2}}{\ln 2}$; $m = N\,m_\text{a}$
**Muunnokset:** $30{,}1\,\text{a} = 30{,}1 \cdot 3{,}156 \cdot 10^{7}\,\text{s} = 9{,}500 \cdot 10^{8}\,\text{s}$, $m_\text{a} = 137\,\text{u} = 137 \cdot 1{,}66 \cdot 10^{-27}\,\text{kg} = 2{,}274 \cdot 10^{-25}\,\text{kg}$ ja lopuksi $1\,\text{kg} = 10^{12}\,\text{ng}$
**Sijoitus:** $N = \dfrac{1047{,}6\,\tfrac{1}{\text{s}} \cdot 9{,}500 \cdot 10^{8}\,\text{s}}{0{,}6931} = 1{,}436 \cdot 10^{12}$ ja $m = 1{,}436 \cdot 10^{12} \cdot 2{,}274 \cdot 10^{-25}\,\text{kg} = 3{,}27 \cdot 10^{-13}\,\text{kg} = 0{,}327\,\text{ng}$
**Vastaus:** Kilogrammassa sieniä on noin $1{,}44 \cdot 10^{12}$ cesium-137-ydintä. Niiden massa on noin $0{,}327\,\text{ng}$. Vastauksissa on kolme merkitsevää numeroa kuten puoliintumisajassa.
**Järkevyys:** Ytimiä on biljoonia, mutta massa on alle nanogramman, koska yksi atomi on hyvin kevyt. Hajoamisvakio $\lambda = 7{,}30 \cdot 10^{-10}\,\tfrac{1}{\text{s}}$ on pieni. Siksi tuhat hajoamista sekunnissa vaatii valtavan määrän ytimiä.

### Yleisiä virheitä
- a-kohdassa beeta miinus -hajoamisessa järjestysluku pienennetään tai massaluku muutetaan. Joskus antineutriino unohdetaan.
- a-kohdassa energia sijoitetaan kiloelektronivoltteina kaavaan, jossa $h$ on yksikössä $\text{J}\,\text{s}$.
- b-kohdassa aktiivisuus puolitetaan vain kerran, koska aikaa on ”noin yksi puoliintumisaika”. Joskus aktiivisuutta vähennetään lineaarisesti eli tasaisesti.
- c-kohdassa unohdetaan kertoa massalla, tai sievertit muunnetaan millisieverteiksi väärään suuntaan.
- d-kohdassa puoliintumisaika sijoitetaan vuosina. Silloin ytimiä saadaan $3{,}2 \cdot 10^{7}$-kertaisesti liian vähän (vuoden sekuntimäärä).

## fy9-moderni-s2

### a)
**Annettu:** $E_n = -\tfrac{E_0}{n^2}$, $E_0 = 13{,}6\,\text{eV}$, siirtymä tasolta $3$ tasolle $2$, $h = 6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s}$, $c = 2{,}998 \cdot 10^{8}\,\text{m/s}$
**Kysytty:** viivan aallonpituus $\lambda$
**Periaate:** Kun elektroni siirtyy ylemmältä tasolta alemmalle, atomi lähettää fotonin. Fotonin energia on tasojen erotus, koska energia säilyy (luku *Vetyatomin energiatasot ja Bohrin malli*). Fotonin energiasta saadaan aallonpituus (luku *Valosähköinen ilmiö ja fotoni*).
**Kaava:** $E_\text{f} = E_3 - E_2 = E_0\left(\tfrac{1}{2^2} - \tfrac{1}{3^2}\right)$ ja $E_\text{f} = \dfrac{hc}{\lambda}$, joten $\lambda = \dfrac{hc}{E_0\left(\tfrac{1}{2^2} - \tfrac{1}{3^2}\right)}$
**Muunnokset:** $1{,}8889\,\text{eV} = 1{,}8889 \cdot 1{,}602 \cdot 10^{-19}\,\text{J} = 3{,}0260 \cdot 10^{-19}\,\text{J}$ ja lopuksi $1\,\text{nm} = 10^{-9}\,\text{m}$
**Sijoitus:** $E_3 - E_2 = 13{,}6\,\text{eV} \cdot \left(\tfrac{1}{4} - \tfrac{1}{9}\right) = 13{,}6\,\text{eV} \cdot \tfrac{5}{36} = 1{,}8889\,\text{eV}$, joten $\lambda = \dfrac{6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s} \cdot 2{,}998 \cdot 10^{8}\,\text{m/s}}{3{,}0260 \cdot 10^{-19}\,\text{J}} = 6{,}565 \cdot 10^{-7}\,\text{m} = 656{,}5\,\text{nm}$
**Vastaus:** $\lambda \approx 656\,\text{nm}$. Vastauksessa on kolme merkitsevää numeroa kuten luvussa $13{,}6\,\text{eV}$.
**Järkevyys:** Tulos poikkeaa laboratorioarvosta $656{,}3\,\text{nm}$ vain $0{,}03\,\%$. Fotoni, jonka energia on $1{,}9\,\text{eV}$, on punaista valoa, kuten viivan nimi kertoo.

### b)
**Annettu:** laboratorioarvo $\lambda_0 = 656{,}3\,\text{nm}$, havaittu $\lambda = 671{,}8\,\text{nm}$, $c = 2{,}998 \cdot 10^{5}\,\text{km/s}$, $H_0 = 70\,\tfrac{\text{km/s}}{\text{Mpc}}$
**Kysytty:** etääntymisnopeus $v$ ja etäisyys $d$
**Periaate:** Avaruus laajenee, ja kaukaiset galaksit etääntyvät eli loittonevat meistä. Siksi niiden valon aallonpituus on venynyt. Punasiirtymä $z$ kertoo, kuinka paljon aallonpituus on venynyt. Kun $z$ on pieni, etääntymisnopeus on $v = cz$. Hubblen lain mukaan nopeus on suoraan verrannollinen etäisyyteen (luku *Maailmankaikkeuden kehitys*).
**Kaava:** $z = \dfrac{\lambda - \lambda_0}{\lambda_0}$, $v = cz$ ja $v = H_0 d$, joten $d = \dfrac{v}{H_0}$
**Muunnokset:** Aallonpituudet ovat samassa yksikössä. Nopeudet ovat yksikössä $\tfrac{\text{km}}{\text{s}}$. Siksi muunnoksia ei tarvita.
**Sijoitus:** $$
\begin{aligned}
z &= \dfrac{671{,}8\,\text{nm} - 656{,}3\,\text{nm}}{656{,}3\,\text{nm}} \\
&= \dfrac{15{,}5\,\text{nm}}{656{,}3\,\text{nm}} \\
&= 0{,}02362
\end{aligned}
$$, $v = 2{,}998 \cdot 10^{5}\,\text{km/s} \cdot 0{,}02362 = 7080\,\text{km/s}$ ja $d = \dfrac{7080\,\text{km/s}}{70\,\tfrac{\text{km/s}}{\text{Mpc}}} = 101{,}1\,\text{Mpc}$
**Vastaus:** Galaksi etääntyy nopeudella $v \approx 7080\,\text{km/s}$. Vastauksessa on kolme merkitsevää numeroa kuten aallonpituuksien erotuksessa $15{,}5\,\text{nm}$. Galaksi on noin $1{,}0 \cdot 10^{2}\,\text{Mpc}$:n etäisyydellä. Tässä on kaksi merkitsevää numeroa kuten Hubblen vakiossa.
**Järkevyys:** Nopeus on noin $2\,\%$ valon nopeudesta, joten $v = cz$ pätee. $100\,\text{Mpc}$ on noin $330$ miljoonaa valovuotta. Se on kauempana kuin lähigalaksien joukot. Etäisyys on kuitenkin sellainen, että galaksin voi havaita helposti kaukoputkella.

### c)
**Annettu:** syaanin viivan laboratorioarvo $\lambda_0 = 486{,}1\,\text{nm}$, punasiirtymä $z = 0{,}02362$ (b-kohta)
**Kysytty:** havaittu aallonpituus $\lambda$
**Periaate:** Avaruuden laajeneminen venyttää kaikkia aallonpituuksia samassa suhteessa. Siksi punasiirtymä on sama spektrin jokaiselle viivalle (luku *Maailmankaikkeuden kehitys*).
**Kaava:** $z = \dfrac{\lambda - \lambda_0}{\lambda_0}$, joten $\lambda = \lambda_0(1 + z)$
**Muunnokset:** Aallonpituus pysyy nanometreinä, joten muunnoksia ei tarvita.
**Sijoitus:** $\lambda = 486{,}1\,\text{nm} \cdot (1 + 0{,}02362) = 497{,}58\,\text{nm}$
**Vastaus:** $\lambda \approx 497{,}6\,\text{nm}$. Vastauksessa on neljä merkitsevää numeroa kuten laboratorioarvossa. Siirtymä $z$ tunnetaan kolmen numeron tarkkuudella, mutta se muuttaa vain viimeisiä numeroita.
**Järkevyys:** Siirtymä $11{,}5\,\text{nm}$ on pienempi kuin punaisen viivan $15{,}5\,\text{nm}$. Syy on se, että lyhyempi aallonpituus venyy samassa suhteessa vähemmän nanometrejä. Energiaerosta $13{,}6\,\text{eV}\left(\tfrac{1}{4} - \tfrac{1}{16}\right)$ laskettu aallonpituus on $486{,}3\,\text{nm}$. Tasot ja syaani viiva sopivat siis yhteen.

### d)
**Kysytty:** miksi vedyn viivat näkyvät galaksin spektrissä tummina
**Periaate:** Kuuma ja tiheä kappale lähettää jatkuvan spektrin. Harva kaasu absorboi vain fotoneja, joiden energia on täsmälleen kahden energiatason erotus (luvut *Spektrit paljastavat atomin energiatasot* ja *Vetyatomin energiatasot ja Bohrin malli*).
**Mallivastaus:** Galaksin valo on sen tähtien valoa. Tähden kuuma ja tiheä pinta lähettää jatkuvan spektrin, jossa on kaikkia aallonpituuksia. Valo kulkee tähden uloimpien kaasukerrosten läpi. Ne ovat harvempia ja viileämpiä, ja niissä on vetyä.

Vetyatomi absorboi fotonin vain, jos fotonin energia on täsmälleen kahden energiatason erotus. Esimerkiksi punaiselle viivalle $E_3 - E_2 = 1{,}89\,\text{eV}$. Atomi virittyy. Pian se purkautuu ja lähettää samanlaisen fotonin, mutta satunnaiseen suuntaan. Siksi näillä aallonpituuksilla meidän suuntaamme tulee vähemmän valoa kuin viereisillä aallonpituuksilla. Viivat näkyvät tummina absorptioviivoina.

Kirkkaita viivoja nähtäisiin, jos katsottaisiin harvaa kuumaa kaasua ilman jatkuvaa spektriä sen takana. Näin on esimerkiksi kaasupurkausputkessa.

### Yleisiä virheitä
- a-kohdassa lasketaan yhden tason energia, esimerkiksi $|E_3| = 1{,}51\,\text{eV}$, eikä tasojen erotusta.
- a-kohdassa elektronivoltit sijoitetaan kaavaan, jossa $h$ on yksikössä $\text{J}\,\text{s}$. Silloin aallonpituudeksi tulee noin $10^{-25}\,\text{m}$, eli tulos on noin $10^{19}$ kertaa liian pieni.
- b-kohdassa punasiirtymä lasketaan jakamalla havaitulla aallonpituudella, tai jakaminen unohdetaan. Silloin $z = 15{,}5$.
- b-kohdassa nopeus sijoitetaan metreinä sekunnissa Hubblen lakiin, vaikka $H_0$ on yksikössä $\tfrac{\text{km/s}}{\text{Mpc}}$.
- c-kohdassa syaaniin viivaan lisätään sama $15{,}5\,\text{nm}$ kuin punaiseen viivaan. Sama on kuitenkin vain suhteellinen muutos.
- d-kohdassa sanotaan, että viivat ovat tummia, koska galaksi on kaukana tai koska punasiirtymä tummentaa ne.

### Hyväksytään myös
- c-kohdassa suhteella $$
\begin{aligned}
\lambda &= 486{,}1\,\text{nm} \cdot \dfrac{671{,}8}{656{,}3} \\
&= 497{,}6\,\text{nm}
\end{aligned}
$$, koska $1 + z$ on havaitun arvon ja laboratorioarvon suhde.

## fy9-moderni-s3

### a)
**Kysytty:** kuvaaja, jossa pysäytysjännite $U$ on valon taajuuden $f$ funktiona
**Kuvaaja:** Taajuus lasketaan aallonpituudesta, $f = \tfrac{c}{\lambda}$. Esimerkiksi $\tfrac{2{,}998 \cdot 10^{8}\,\text{m/s}}{365 \cdot 10^{-9}\,\text{m}} = 8{,}214 \cdot 10^{14}\,\text{Hz}$. Aallonpituuksien $365$–$505\,\text{nm}$ taajuudet ovat $8{,}214$, $7{,}402$, $6{,}876$, $6{,}379$ ja $5{,}937$ kertaa $10^{14}\,\text{Hz}$. Vaaka-akselilla on $f\ (10^{14}\,\text{Hz})$ ja pystyakselilla $U\ (\text{V})$. Aallonpituudelle $590\,\text{nm}$ ei piirretä pistettä. Silloin valovirtaa ei synny lainkaan, joten pysäytysjännitettä ei ole. Pisteitä ei yhdistetä murtoviivaksi.

<svg data-fig="fy9-moderni-s3-p" viewBox="0 0 600 400" role="img" aria-label="Kuvaaja: pysäytysjännite U voltteina valon taajuuden f funktiona. Taajuusakselin yksikkö on 10 potenssiin 14 hertsiä. Vaaka-akseli alkaa arvosta 5,0 ja päättyy arvoon 8,5. Pystyakseli on nollasta 1,4 volttiin. Viisi mustaa pistettä on taajuuksilla 5,94–8,21 ja jännitteillä 0,21–1,15 volttia. Pisteet nousevat tasaisesti ja asettuvat melkein samalle suoralle." style="max-width:100%;font-size:28px">
  <line x1="143.5" y1="340" x2="143.5" y2="66" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="187" y1="340" x2="187" y2="66" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="230.5" y1="340" x2="230.5" y2="66" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="274.5" y1="340" x2="274.5" y2="66" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="318" y1="340" x2="318" y2="66" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="361.5" y1="340" x2="361.5" y2="66" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="405" y1="340" x2="405" y2="66" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="301" x2="405" y2="301" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="261.5" x2="405" y2="261.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="222.5" x2="405" y2="222.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="183.5" x2="405" y2="183.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="144.5" x2="405" y2="144.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="105" x2="405" y2="105" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="66" x2="405" y2="66" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="99" y1="340" x2="419" y2="340" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M431,340 L418,346 L418,334 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="100" y1="341" x2="100" y2="52" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M100,40 L106,53 L94,53 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="143.5" y1="340" x2="143.5" y2="347" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="187" y1="340" x2="187" y2="347" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="161" y="347" width="52" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px">$6{,}0$</div></foreignObject>
  <line x1="230.5" y1="340" x2="230.5" y2="347" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="274.5" y1="340" x2="274.5" y2="347" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="248.5" y="347" width="52" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px">$7{,}0$</div></foreignObject>
  <line x1="318" y1="340" x2="318" y2="347" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="361.5" y1="340" x2="361.5" y2="347" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="335.5" y="347" width="52" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px">$8{,}0$</div></foreignObject>
  <line x1="405" y1="340" x2="405" y2="347" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="93" y1="301" x2="100" y2="301" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="93" y1="261.5" x2="100" y2="261.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="36" y="244.5" width="52" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:28px">$0{,}4$</div></foreignObject>
  <line x1="93" y1="222.5" x2="100" y2="222.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="93" y1="183.5" x2="100" y2="183.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="36" y="166.5" width="52" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:28px">$0{,}8$</div></foreignObject>
  <line x1="93" y1="144.5" x2="100" y2="144.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="93" y1="105" x2="100" y2="105" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="36" y="88" width="52" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:28px">$1{,}2$</div></foreignObject>
  <line x1="93" y1="66" x2="100" y2="66" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="437" y="323" width="158" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:28px">$f\ (10^{14}\,\text{Hz})$</div></foreignObject>
  <foreignObject x="90" y="7" width="71" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:28px">$U\ (\text{V})$</div></foreignObject>
  <circle cx="380" cy="115" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="309.5" cy="183.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="263.5" cy="220.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="220" cy="265.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="181.5" cy="299" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
</svg>

**Mallivastaus:** Pisteet nousevat tasaisesti, kun taajuus kasvaa. Ne asettuvat melkein samalle suoralle. Suurempi taajuus antaa suuremman pysäytysjännitteen. Toisin sanoen elektronit irtoavat suuremmalla liike-energialla.

### b)
**Kysytty:** perustelu sille, että pisteisiin sopii suora, sovitettu suora ja sen jatke akseleille
**Kuvaaja:** Yksi fotoni antaa koko energiansa $hf$ yhdelle elektronille. Osa energiasta kuluu irrotustyöhön $W$. Nopeimmalle elektronille jää liike-energia $E_\text{k,max} = hf - W$ (luku *Valosähköinen ilmiö ja fotoni*).

Kun anodi on negatiivisempi kuin katodi, sähkökenttä jarruttaa elektronia. Silloin elektronin liike-energia muuttuu sähköiseksi potentiaalienergiaksi. Virta loppuu, kun nopeinkin elektroni pysähtyy juuri ennen anodia: $eU = E_\text{k,max}$ (luku *Potentiaalienergia ja potentiaali sähkökentässä*).

Kun nämä yhdistetään, saadaan $eU = hf - W$ eli $U = \tfrac{h}{e}\,f - \tfrac{W}{e}$. Siis $U$ on taajuuden lineaarinen funktio. Sen kulmakerroin on $\tfrac{h}{e}$ ja vakiotermi $-\tfrac{W}{e}$. Suora sovitetaan pisteiden lomitse eli niiden välistä. Suoraa jatketaan katkoviivana pystyakselille asti, koska vakiotermiä tarvitaan irrotustyön määrittämiseen (luku *Graafinen esitys ja suoran sovittaminen*).

<svg data-fig="fy9-moderni-s3-fit" viewBox="0 0 600 470" role="img" aria-label="Kuvaaja: pysäytysjännite U voltteina valon taajuuden f funktiona. Taajuusakseli on nollasta 9 kertaa 10 potenssiin 14 hertsiin, ja jänniteakseli on miinus 2,5:stä plus 1,5 volttiin. Viiteen pisteeseen on sovitettu nouseva suora. Suoraa on jatkettu katkoviivana pystyakselille asti. Suora leikkaa pystyakselin noin arvossa miinus 2,24 volttia ja vaaka-akselin noin kohdassa 5,43 kertaa 10 potenssiin 14 hertsiä. Suoralta on ympyröity pisteet, joita käytetään lukemiseen: nolla ja miinus 2,24 volttia sekä 8,0 kertaa 10 potenssiin 14 hertsiä ja 1,06 volttia." style="max-width:100%;font-size:28px">
  <line x1="130.5" y1="410" x2="130.5" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="164.5" y1="410" x2="164.5" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="199" y1="410" x2="199" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="233.5" y1="410" x2="233.5" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="267.5" y1="410" x2="267.5" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="302" y1="410" x2="302" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="336.5" y1="410" x2="336.5" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="370.5" y1="410" x2="370.5" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="405" y1="410" x2="405" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="367.5" x2="405" y2="367.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="325" x2="405" y2="325" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="282.5" x2="405" y2="282.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="240" x2="405" y2="240" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="155" x2="405" y2="155" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="112.5" x2="405" y2="112.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="70" x2="405" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="410" x2="96" y2="197.5" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <line x1="95" y1="197.5" x2="419" y2="197.5" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M431,197.5 L418,203.5 L418,191.5 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="96" y1="198.5" x2="96" y2="56" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M96,44 L102,57 L90,57 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="130.5" y1="197.5" x2="130.5" y2="204.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="164.5" y1="197.5" x2="164.5" y2="204.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="199" y1="197.5" x2="199" y2="204.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="233.5" y1="197.5" x2="233.5" y2="204.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="267.5" y1="197.5" x2="267.5" y2="204.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="302" y1="197.5" x2="302" y2="204.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="336.5" y1="197.5" x2="336.5" y2="204.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="370.5" y1="197.5" x2="370.5" y2="204.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="405" y1="197.5" x2="405" y2="204.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="410" x2="96" y2="410" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="367.5" x2="96" y2="367.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="47" y="350.5" width="37" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:28px">$-2$</div></foreignObject>
  <line x1="89" y1="325" x2="96" y2="325" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="282.5" x2="96" y2="282.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="47" y="265.5" width="37" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:28px">$-1$</div></foreignObject>
  <line x1="89" y1="240" x2="96" y2="240" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="197.5" x2="96" y2="197.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="61" y="180.5" width="23" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:28px">$0$</div></foreignObject>
  <line x1="89" y1="155" x2="96" y2="155" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="112.5" x2="96" y2="112.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="61" y="95.5" width="23" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:28px">$1$</div></foreignObject>
  <line x1="89" y1="70" x2="96" y2="70" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="437" y="180.5" width="158" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:28px">$f\ (10^{14}\,\text{Hz})$</div></foreignObject>
  <foreignObject x="86" y="11" width="71" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:28px">$U\ (\text{V})$</div></foreignObject>
  <foreignObject x="153" y="204.5" width="23" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px">$2$</div></foreignObject>
  <foreignObject x="222" y="204.5" width="23" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px">$4$</div></foreignObject>
  <foreignObject x="290.5" y="204.5" width="23" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px">$6$</div></foreignObject>
  <foreignObject x="359" y="204.5" width="23" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px">$8$</div></foreignObject>
  <polyline points="291,188.5 388.5,89.5" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <polyline points="96,388 291,188.5" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="8 6"/>
  <circle cx="378" cy="100" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="350" cy="129.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="332" cy="145.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="315" cy="165" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="300" cy="179.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="96" cy="388" r="11" fill="none" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="370.5" cy="107.5" r="11" fill="none" stroke="#1f2933" stroke-width="1.5"/>
  <line x1="370.5" y1="107.5" x2="370.5" y2="410" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="96" y1="107.5" x2="370.5" y2="107.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <circle cx="282.5" cy="197.5" r="6" fill="#2b8a3e"/>
  <foreignObject x="252.5" y="253" width="226" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:28px;color:#2b8a3e"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$f_0 \approx 5{,}43 \cdot 10^{14}\,\text{Hz}$</span></div></foreignObject>
  <foreignObject x="108" y="371" width="154" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:28px;color:#2b8a3e"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$-\tfrac{W}{e} \approx -2{,}24\,\text{V}$</span></div></foreignObject>
  <foreignObject x="247" y="299.5" width="52" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:28px">$k = \tfrac{h}{e}$</div></foreignObject>
</svg>

**Mallivastaus:** Mallin $U = \tfrac{h}{e}\,f - \tfrac{W}{e}$ mukaan pisteiden pitää olla suoralla. Pisteet ovatkin noin $0{,}01\,\text{V}$:n tarkkuudella samalla suoralla. Sovitettu suora leikkaa pystyakselin noin kohdassa $-2{,}24\,\text{V}$ ja vaaka-akselin noin kohdassa $5{,}43 \cdot 10^{14}\,\text{Hz}$. Suoran jatke negatiivisiin jännitteisiin on vain matemaattinen apu. Kun taajuus on pienempi kuin rajataajuus, elektroneja ei irtoa lainkaan.

### c)
**Annettu:** b-kohdan sovitettu suora, $e = 1{,}602 \cdot 10^{-19}\,\text{C}$
**Kysytty:** Planckin vakio $h$ ja sen vertailu arvoon $6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s}$
**Periaate:** Mallin $U = \tfrac{h}{e}\,f - \tfrac{W}{e}$ mukaan suoran kulmakerroin on $k = \tfrac{h}{e}$. Kulmakerroin luetaan kahdesta sovitetun suoran pisteestä, jotka ovat kaukana toisistaan. Mittauspisteitä ei käytetä (luku *Graafinen esitys ja suoran sovittaminen*).
**Kuvaajan lukeminen:** Suoralta luetaan pisteet $(0;\ -2{,}24\,\text{V})$ ja $(8{,}0 \cdot 10^{14}\,\text{Hz};\ 1{,}06\,\text{V})$.
**Kaava:** $k = \dfrac{\Delta U}{\Delta f}$ ja $k = \dfrac{h}{e}$, joten $h = ek$
**Muunnokset:** $1\,\text{C} \cdot 1\,\text{V} \cdot 1\,\text{s} = 1\,\text{J}\,\text{s}$, koska $1\,\text{V} = 1\,\tfrac{\text{J}}{\text{C}}$ ja $\tfrac{1}{\text{Hz}} = 1\,\text{s}$.
**Sijoitus:** $k = \dfrac{1{,}06\,\text{V} - (-2{,}24\,\text{V})}{8{,}0 \cdot 10^{14}\,\text{Hz} - 0} = \dfrac{3{,}30\,\text{V}}{8{,}0 \cdot 10^{14}\,\tfrac{1}{\text{s}}} = 4{,}125 \cdot 10^{-15}\,\text{V}\,\text{s}$, joten $$
\begin{aligned}
h &= 1{,}602 \cdot 10^{-19}\,\text{C} \cdot 4{,}125 \\
&\cdot 10^{-15}\,\text{V}\,\text{s} \\
&= 6{,}608 \cdot 10^{-34}\,\text{J}\,\text{s}
\end{aligned}
$$
**Vastaus:** $h \approx 6{,}61 \cdot 10^{-34}\,\text{J}\,\text{s}$. Vastauksessa on kolme merkitsevää numeroa, koska jännitteet luetaan kuvaajalta noin sadasosavoltin tarkkuudella. Tulos on $0{,}3\,\%$ pienempi kuin taulukkoarvo $6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s}$.
**Järkevyys:** Ero on paljon pienempi kuin lukemisen epävarmuus, joka on noin $1\,\%$. Mittaus siis tukee mallia. Kulmakerroin ei riipu siitä, mitä ainetta katodi on. Siksi mikä tahansa metalli antaisi saman $h$:n.

### d)
**Annettu:** b-kohdan suora, joka leikkaa pystyakselin kohdassa $b = -2{,}24\,\text{V}$, kulmakerroin $k = 4{,}125 \cdot 10^{-15}\,\text{V}\,\text{s}$ (c-kohta), $\lambda = 590\,\text{nm}$
**Kysytty:** irrotustyö $W$ elektronivoltteina, rajataajuus $f_0$ ja selitys sille, mitä aallonpituudella $590\,\text{nm}$ tapahtuu
**Periaate:** Suoran vakiotermi on $-\tfrac{W}{e}$. Siksi irrotustyö elektronivoltteina on vakiotermin itseisarvo. Rajataajuudella fotonin energia riittää juuri irrotustyöhön, ja $U = 0$. Siksi rajataajuus on kohta, jossa suora leikkaa vaaka-akselin. Valon intensiteetti muuttaa vain fotonien määrää. Se ei muuta yhden fotonin energiaa (luku *Valosähköinen ilmiö ja fotoni*).
**Kuvaajan lukeminen:** Suora leikkaa pystyakselin kohdassa $-2{,}24\,\text{V}$ ja vaaka-akselin noin kohdassa $5{,}43 \cdot 10^{14}\,\text{Hz}$.
**Kaava:** $b = -\dfrac{W}{e}$, joten $W = -e\,b$; $hf_0 = W$, joten $f_0 = \dfrac{W}{h} = -\dfrac{b}{k}$, koska $k = \dfrac{h}{e}$; $f = \dfrac{c}{\lambda}$ ja $E = hf$
**Muunnokset:** $e \cdot 1\,\text{V} = 1\,\text{eV}$, joten suoraan $W = 2{,}24\,\text{eV}$. Aallonpituus $590\,\text{nm} = 590 \cdot 10^{-9}\,\text{m}$. Energia muunnetaan elektronivolteiksi, kun se jaetaan luvulla $1{,}602 \cdot 10^{-19}\,\tfrac{\text{J}}{\text{eV}}$.
**Sijoitus:** $W = -e \cdot (-2{,}24\,\text{V}) = 2{,}24\,\text{eV}$ ja $f_0 = -\dfrac{-2{,}24\,\text{V}}{4{,}125 \cdot 10^{-15}\,\text{V}\,\text{s}} = 5{,}43 \cdot 10^{14}\,\text{Hz}$. Aallonpituudella $590\,\text{nm}$: $f = \dfrac{2{,}998 \cdot 10^{8}\,\text{m/s}}{590 \cdot 10^{-9}\,\text{m}} = 5{,}08 \cdot 10^{14}\,\text{Hz}$ ja $E = \dfrac{6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s} \cdot 5{,}08 \cdot 10^{14}\,\tfrac{1}{\text{s}}}{1{,}602 \cdot 10^{-19}\,\tfrac{\text{J}}{\text{eV}}} = 2{,}10\,\text{eV}$
**Vastaus:** Kaliumin irrotustyö on $W \approx 2{,}24\,\text{eV}$, ja rajataajuus on $f_0 \approx 5{,}43 \cdot 10^{14}\,\text{Hz}$. Vastauksissa on kolme merkitsevää numeroa kuvaajan lukutarkkuuden mukaan. Aallonpituuden $590\,\text{nm}$ valon taajuus $5{,}08 \cdot 10^{14}\,\text{Hz}$ on pienempi kuin rajataajuus. Toisin sanoen yhden fotonin energia $2{,}10\,\text{eV}$ ei riitä irrottamaan elektronia. Kymmenkertainen valomäärä tarkoittaa kymmenkertaista määrää samanlaisia fotoneja. Yksi fotoni antaa energiansa yhdelle elektronille. Siksi elektroneja ei irtoa vieläkään, eikä valovirtaa synny.
**Järkevyys:** Rajataajuutta vastaa aallonpituus $\tfrac{c}{f_0} \approx 552\,\text{nm}$. Se on vihreää valoa. Keltainen $590\,\text{nm}$:n valo on siis rajan väärällä puolella. Kaikki lyhyemmät mitatut aallonpituudet ($365$–$505\,\text{nm}$) ovat oikealla puolella, kuten taulukossa. Alkalimetallien irrotustyöt ovat noin $2\,\text{eV}$, joten tulos on uskottava.

### Yleisiä virheitä
- a-kohdassa vaaka-akselille piirretään aallonpituus. Silloin pisteet eivät ole suoralla. Joskus pisteet yhdistetään murtoviivaksi.
- a-kohdassa aallonpituudelle $590\,\text{nm}$ piirretään piste $U = 0$, vaikka virtaa ei synny lainkaan.
- b-kohdassa suora pakotetaan kulkemaan origon kautta. Silloin irrotustyötä ei voi määrittää.
- c-kohdassa kulmakerroin luetaan kahdesta mittauspisteestä eikä sovitetusta suorasta. Joskus $10^{14}$ unohdetaan, jolloin $h \approx 6{,}6 \cdot 10^{-20}\,\text{J}\,\text{s}$.
- d-kohdassa irrotustyö ilmoitetaan negatiivisena tai jouleina, vaikka kysytään elektronivoltteja.
- d-kohdassa väitetään, että kirkkaampi valo irrottaa elektroneja, koska energiaa on enemmän.

### Hyväksytään myös
- c-kohdassa sovitus laskimella tai taulukkolaskennalla: $k = 4{,}13 \cdot 10^{-15}\,\text{V}\,\text{s}$, $h = 6{,}61 \cdot 10^{-34}\,\text{J}\,\text{s}$ ja vakiotermi $-2{,}24\,\text{V}$.
- d-kohdassa rajataajuus suoran yhtälöstä $f_0 = \tfrac{W}{h}$ c-kohdan arvolla tai suoraan siitä kohdasta, jossa suora leikkaa vaaka-akselin.

## fy9-moderni-s4

### a)
**Kysytty:** pitääkö väite 1 paikkansa ja miten radon aiheuttaa säteilyannoksen
**Periaate:** Alfahiukkanen on raskas, ja sillä on kaksinkertainen varaus. Siksi se ionisoi tiheästi ja menettää energiansa lyhyellä matkalla: ilmassa muutamassa senttimetrissä ja kudoksessa alle kymmenesosamillimetrissä. Ulkopuolinen alfasäteily pysähtyy ihon kuolleeseen pintakerrokseen. Elimistön sisällä alfahiukkanen kuitenkin osuu suoraan eläviin soluihin. Siksi sen säteilyn painotuskerroin on $20$ (luku *Ionisoiva säteily ja elimistö*).

Radon on kaasu. Sen lyhytikäiset hajoamistuotteet ovat kiinteitä aineita, jotka tarttuvat ilman pölyhiukkasiin (luku *Säteilyannos ja säteilyturvallisuus Suomessa*).
**Mallivastaus:** Väitteen ensimmäinen osa pitää paikkansa. Radonin alfasäteily ei kulje paperin eikä ihon läpi. Siksi huoneen ilmassa oleva radon ei säteilytä ihoa vaarallisesti ulkopuolelta. Johtopäätös on silti väärä.

Radon ja sen hajoamistuotteet hengitetään keuhkoihin. Hajoamistuotteet ovat poloniumin, lyijyn ja vismutin isotooppeja, ja ne tarttuvat keuhkoputkien pintaan. Siellä niiden alfahiukkaset osuvat suoraan keuhkojen soluihin. Alfahiukkanen antaa koko energiansa, useita megaelektronivoltteja, muutaman solun matkalle. Se voi katkaista DNA:n molemmat juosteet. Siksi saman absorboituneen annoksen ekvivalenttiannos on $20$-kertainen fotonisäteilyyn verrattuna.

Radon on Suomessa suurin yksittäinen säteilyannoksen lähde. Tupakoinnin jälkeen se on yleisin keuhkosyövän aiheuttaja. Asunnon pitoisuus $450\,\tfrac{\text{Bq}}{\text{m}^3}$ on $1{,}5$-kertainen viitearvoon $300\,\tfrac{\text{Bq}}{\text{m}^3}$ verrattuna. Siksi korjaustoimet kannattavat.

### b)
**Kysytty:** pitääkö väite 2 paikkansa, kuinka suuri osa radonytimistä on hajoamatta kuukauden kuluttua ja häviääkö radon
**Periaate:** Suuri joukko radonytimiä hajoaa hajoamislain mukaan. Jäljellä oleva osuus on $\left(\tfrac{1}{2}\right)^{t/T_{1/2}}$ (luku *Hajoamislaki ja puoliintumisaika*). Laki koskee vain niitä ytimiä, jotka ovat huoneessa alussa. Uusia radonytimiä syntyy koko ajan radiumista maaperän uraanin hajoamissarjassa. Niitä virtaa sisään perustusten raoista (luku *Säteilyannos ja säteilyturvallisuus Suomessa*).
**Mallivastaus:** Kuukausi, $30\,\text{vrk}$, on $\tfrac{30\,\text{vrk}}{3{,}8\,\text{vrk}} = 7{,}89$ puoliintumisaikaa. Huoneessa alussa olleista radonytimistä on siis jäljellä $\left(\tfrac{1}{2}\right)^{7{,}89} = 0{,}0042$ eli noin $0{,}4\,\%$. Laskelma on oikein, mutta väite on silti väärä.

Radon syntyy radium-226:sta, jonka puoliintumisaika on noin $1600$ vuotta. Hajoamissarja alkaa uraani-238:sta. Molemmat ovat maaperässä ja kalliossa, joten radonia syntyy koko ajan uudelleen.

Lämmin sisäilma nousee ylös ja poistuu. Silloin talon alaosaan syntyy alipaine eli pienempi paine kuin ulkona. Alipaine imee maaperästä radonpitoista ilmaa sisään perustusten raoista. Radonin keskimääräinen elinaika on noin $5{,}5$ vuorokautta. Hajoaminen poistaa radonia siis vain vähän. Radonia poistuu pääasiassa ilmanvaihdon mukana. Kun ikkunat ovat kiinni, ilmanvaihto on hidasta, ja pitoisuus asettuu korkealle tasolle. Tiiviisti suljetussa asunnossa pitoisuus yleensä kasvaa, koska ilma vaihtuu vähemmän.

Pitoisuutta pienennetään kolmella tavalla: tehostetaan ilmanvaihtoa, tiivistetään perustusten raot ja asennetaan radonimuri. Radonimuri imee ilman talon alta ulos.

### c)
**Kysytty:** pitääkö väite 3 paikkansa
**Periaate:** Radioaktiivisuus on epävakaiden ytimien ominaisuus: ydin hajoaa ja lähettää säteilyä. Röntgensäteily on fotonisäteilyä. Sitä syntyy röntgenputkessa vain silloin, kun putkessa on jännite (luku *Säteily lääketieteessä ja teknologiassa*). Röntgenfotonin energia, noin $60\,\text{keV}$, riittää ionisoimaan atomeja. Se on kuitenkin liian pieni muuttamaan ytimiä (luku *Ionisoiva säteily ja elimistö*).
**Mallivastaus:** Väite on väärä. Hammasröntgenissä naapuria säteilytettiin hetken ulkoisella röntgensäteilyllä. Jokainen fotoni joko kulki kudoksen läpi kuvalevylle tai absorboitui ja ionisoi atomin kuvauksen aikana.

Fotoneja ei jää elimistöön. Niiden energia, noin $60\,\text{keV}$, ei riitä muuttamaan atomiytimiä epävakaiksi, sillä ytimen hiukkasten sidosenergiat ovat megaelektronivolttien luokkaa. Kun laite sammuu, säteilyä ei enää ole. Säteilyn kannalta naapuri on täsmälleen samanlainen kuin ennen.

Ihminen voi olla hetken säteilylähde vain, jos hänen elimistöönsä viedään radioaktiivista ainetta. Näin on esimerkiksi isotooppitutkimuksen merkkiaineen kanssa tai kilpirauhasen jodihoidossa. Silloin sairaala antaa ohjeet. Lasten ei siis tarvitse välttää naapuria. Lisäksi hammasröntgenkuvan annos, noin $0{,}01\,\text{mSv}$, on pieni verrattuna asunnon radonin annokseen.

### Yleisiä virheitä
- a-kohdassa sanotaan, että alfasäteily on vaaratonta tai vaarallista. Ulkoista säteilyä ja hengitettyjä hajoamistuotteita ei kuitenkaan erotella.
- b-kohdassa lasketaan, että kuukaudessa radon puolittuu kerran tai että $2 \cdot 3{,}8\,\text{vrk}$:ssa kaikki hajoaa.
- b-kohdassa todetaan, että radon häviää, koska laskelma antaa alle $1\,\%$. Ei huomata, että radonia syntyy koko ajan lisää.
- c-kohdassa sekoitetaan säteily ja radioaktiivinen aine, tai väitetään, että röntgensäteily ”jää kehoon”.

## fy9-moderni-s5

### a)
**Annettu:** pulssimäärät $10\,\text{s}$:n jaksoissa ajanhetkillä $0$–$300\,\text{s}$ ($11$ lukemaa), alussa $398$ ja lopussa $104$, tausta $5$ pulssia $10\,\text{s}$:ssa
**Kysytty:** puoliintumisaika $T_{1/2}$ taustasäteily huomioon ottaen
**Periaate:** GM-putki laskee sekä näytteen että taustasäteilyn pulssit, joten näytteen osuus saadaan vähentämällä tausta jokaisesta lukemasta. Näytteen pulssimäärä on verrannollinen aktiivisuuteen, ja suuren ydinjoukon aktiivisuus pienenee hajoamislain mukaan, koska jokainen ydin hajoaa samalla todennäköisyydellä (luku *Hajoamislaki ja puoliintumisaika*). Kaikki $11$ pistettä käytetään: pisteisiin sovitetaan suora. Yksittäinen lukema vaihtelee satunnaisesti, joten yksi lukema ei riitä.
**Kuvaajan lukeminen:** Taustan vähentämisen jälkeen kaikista $11$ lukemasta lasketaan $\ln N$ ($N$ pulssia $10\,\text{s}$:ssa, esimerkiksi $\ln 393 = 5{,}974$ ja $\ln 99 = 4{,}595$), ja pisteet $(t,\ \ln N)$ piirretään pisteinä. Kun väheneminen on eksponentiaalista, pisteet ovat $\ln N$:n suhteen suoralla. Siksi pisteisiin sovitetaan yksi suora koko välille $0$–$300\,\text{s}$. Kulmakerroin $k$ luetaan suoralta kahdesta kaukana toisistaan olevasta pisteestä, esimerkiksi $(0;\ 5{,}993)$ ja $(300\,\text{s};\ 4{,}635)$, eikä yksittäisistä mittauspisteistä.
**Kaava:** $N = N_0 e^{-\lambda t}$, joten $\ln N = \ln N_0 - \lambda t$. Suoran kulmakerroin on $k = -\lambda$, ja $T_{1/2} = \dfrac{\ln 2}{\lambda}$, joten $T_{1/2} = \dfrac{\ln 2}{-k}$, missä $k = \dfrac{\Delta(\ln N)}{\Delta t}$
**Muunnokset:** Kaikki pulssimäärät ovat samassa yksikössä, pulssia $10\,\text{s}$:ssa, ja $\ln N$ on paljas luku, joten muunnoksia ei tarvita.
**Sijoitus:** Sovitetun suoran kulmakerroin on $k = \dfrac{4{,}635 - 5{,}993}{300\,\text{s} - 0\,\text{s}} = -4{,}528 \cdot 10^{-3}\,\tfrac{1}{\text{s}}$, joten $T_{1/2} = \dfrac{0{,}6931}{4{,}528 \cdot 10^{-3}\,\tfrac{1}{\text{s}}} = 153{,}1\,\text{s}$
**Vastaus:** $T_{1/2} \approx 153\,\text{s}$, kolme merkitsevää numeroa, mutta laskentojen satunnaisvaihtelu tekee viimeisestä numerosta epävarman. Ilman taustan vähentämistä sovitus antaisi $157\,\text{s}$; sovitus käyttää kaikkia pisteitä.
**Järkevyys:** Kahden päätepisteen laskulla $T_{1/2} = \dfrac{t \ln 2}{\ln (N_0 : N)} = \dfrac{300\,\text{s} \cdot 0{,}6931}{\ln (393 : 99)} = 151\,\text{s}$, joka poikkeaa sovituksesta vain $1{,}5\,\%$. Pulssimäärä on $300\,\text{s}$:ssa pudonnut $393$:sta noin $99$:ään eli noin neljäsosaan, kaksi puoliintumisaikaa antaisi $\tfrac{393}{4} \approx 98$, joten $T_{1/2} \approx \tfrac{300\,\text{s}}{2} = 150\,\text{s}$ on oikeaa luokkaa.

### b)
**Kysytty:** ryhmän johtopäätöksen arvio
**Periaate:** Ytimellä ei ole muistia eikä ikää. Jokainen barium-137m-ydin hajoaa samalla todennäköisyydellä sekunnissa. Ei ole väliä, kuinka kauan ydin on ollut olemassa (luku *Hajoamislaki ja puoliintumisaika*). GM-putken pulssimäärä vaihtelee satunnaisesti noin $\sqrt{N}$:n verran (luku *Mittaaminen ja mittauksen luotettavuus*).
**Mallivastaus:** Ryhmän selitys on väärä. Kun näyte seisoo minuutin, sen aktiivisuus pienenee. Puoliintumisaika ei kuitenkaan muutu, koska jäljellä olevat ytimet hajoavat täsmälleen samalla todennäköisyydellä kuin ennen.

Ero johtuu menetelmästä. Ryhmä luki puoliintumisajan yhden pisteparin väliltä, ja yksittäinen lukema vaihtelee satunnaisesti. Esimerkiksi $212$ pulssin lukeman epävarmuus on noin $\sqrt{212} \approx 15$ pulssia eli $7\,\%$. Kohdan $150\,\text{s}$ lukema on sattumalta suuri. Se siirtää lukemaa myöhemmäksi.

Myös se oli virhe, että taustaa ei vähennetty. Alussa tausta on vain $1\,\%$ lukemasta, mutta lopussa jo $5\,\%$. Jos taustaa ei vähennetä, väheneminen näyttää hitaammalta, ja puoliintumisaika näyttää pidemmältä. Lisäksi tausta mitattiin vain kerran $10\,\text{s}$:n ajan. Siksi sen arvo $5 \pm 2$ on hyvin epätarkka.

Johtopäätös ”$166\,\text{s}$” ei siis ole luotettava. Kun tausta vähennetään ja käytetään kaikkia pisteitä, saadaan noin $153\,\text{s}$. Tämä vastaa kirjan arvoa.

### c)
**Kysytty:** miten mittausta ja tulosten käsittelyä voi parantaa
**Periaate:** Satunnaisvirhe pienenee, kun pulsseja lasketaan enemmän tai mittaus toistetaan. Systemaattinen virhe poistetaan korjaamalla sen syy. Kaikki mittauspisteet otetaan käyttöön sovittamalla malli (luvut *Oma kokeellinen tutkimus: suunnittelu, toteutus ja raportointi* ja *Graafinen esitys ja suoran sovittaminen*).
**Mallivastaus:** Taustaa mitataan pitkään ennen mittausta ja sen jälkeen, esimerkiksi $10\,\text{min}$. Silloin pulsseja kertyy noin $300$, ja taustan epävarmuus on noin $6\,\%$ eikä $45\,\%$. Tausta muunnetaan samaan yksikköön, pulssia $10\,\text{s}$:ssa, ja vähennetään jokaisesta lukemasta.

Laskenta-aikaa voi pidentää esimerkiksi $20\,\text{s}$:iin ja mitata useammin. Silloin yksittäisen lukeman suhteellinen epävarmuus pienenee. Kaikki pisteet käytetään. Piirretään $\ln(N - N_\text{tausta})$ ajan funktiona. Suoran kulmakerroin on $-\tfrac{\ln 2}{T_{1/2}}$. Toinen tapa on sovittaa laskimella malli $N = A\,e^{-Ct} + B$, jossa vakio $B$ on tausta.

Mittaus toistetaan uudella näytteellä, ja tuloksia verrataan. Silloin nähdään hajonta. Näytteen etäisyys GM-putkesta pidetään koko ajan samana. Tulos ilmoitetaan epävarmuuden kanssa, esimerkiksi $T_{1/2} = (152 \pm 4)\,\text{s}$.

### Yleisiä virheitä
- a-kohdassa taustaa ei vähennetä, tai se vähennetään vain alkulukemasta.
- a-kohdassa puoliintumisaika luetaan suoraan lineaarisella interpoloinnilla, ikään kuin väheneminen olisi tasaista.
- b-kohdassa hyväksytään ryhmän selitys ”vanhemmista ytimistä”. Joskus arvioidaan vain laskuvirheitä mainitsematta satunnaista vaihtelua.
- c-kohdassa ehdotetaan vain ”tarkempaa mittaria”. Ei kerrota, mikä mittauksessa muuttuu ja miksi.

### Hyväksytään myös
- a-kohdassa kahden päätepisteen lasku taustan vähentämisen jälkeen: $T_{1/2} = \dfrac{t \ln 2}{\ln (N_0 : N)} \approx 151\,\text{s}$.
- a-kohdassa jokin muu pistepari, jonka pisteet ovat kaukana toisistaan, kun tausta on vähennetty. Tuloksen pitää olla välillä $150$–$156\,\text{s}$.

## fy9-moderni-s6

### a)
**Annettu:** sähköteho $P_\text{s} = 1600\,\text{MW}$, lämpöteho $P_\text{l} = 4300\,\text{MW}$, energia fissiota kohden $E_\text{f} = 200\,\text{MeV}$
**Kysytty:** hyötysuhde $\eta$ ja fissioiden määrä sekunnissa $n$
**Periaate:** Hyötysuhde on hyödyllisen tehon ja käytetyn tehon suhde (luku *Energiantuotanto ja voimalaitosten hyötysuhde*). Reaktorin lämpöteho on yhden fission energia kertaa fissioiden määrä sekunnissa (luku *Fissio, fuusio ja ydinvoima*).
**Kaava:** $\eta = \dfrac{P_\text{s}}{P_\text{l}}$ ja $P_\text{l} = nE_\text{f}$, joten $n = \dfrac{P_\text{l}}{E_\text{f}}$
**Muunnokset:** $$
\begin{aligned}
&200\,\text{MeV} \\
&= 200 \cdot 10^{6} \cdot 1{,}602 \cdot 10^{-19}\,\text{J} \\
&= 3{,}204 \cdot 10^{-11}\,\text{J}
\end{aligned}
$$ ja $4300\,\text{MW} = 4300 \cdot 10^{6}\,\text{W}$
**Sijoitus:** $\eta = \dfrac{1600\,\text{MW}}{4300\,\text{MW}} = 0{,}3721 = 37{,}21\,\%$ ja $n = \dfrac{4300 \cdot 10^{6}\,\tfrac{\text{J}}{\text{s}}}{3{,}204 \cdot 10^{-11}\,\text{J}} = 1{,}342 \cdot 10^{20}\,\tfrac{1}{\text{s}}$
**Vastaus:** Hyötysuhde on $\eta \approx 37{,}2\,\%$. Reaktorissa tapahtuu noin $1{,}34 \cdot 10^{20}$ fissiota sekunnissa. Vastauksissa on kolme merkitsevää numeroa kuten tehoissa.
**Järkevyys:** Kun lämpövoimala toimii höyryturbiinilla, sen hyötysuhde on yleensä $30$–$40\,\%$. Fissioita on valtavasti, koska yksi fissio vapauttaa vain noin $3 \cdot 10^{-11}\,\text{J}$.

### b)
**Annettu:** $n = 1{,}342 \cdot 10^{20}\,\tfrac{1}{\text{s}}$ (a-kohta), $1\,\text{a} = 3{,}156 \cdot 10^{7}\,\text{s}$, uraani-235-atomin massa $m_\text{U} = 235\,\text{u}$, $1\,\text{u} = 1{,}661 \cdot 10^{-27}\,\text{kg}$, $P_\text{l} = 4300\,\text{MW}$, $c = 2{,}998 \cdot 10^{8}\,\text{m/s}$
**Kysytty:** vuodessa fissioituvan uraani-235:n massa $m$ ja energiaksi muuttuva massa $\Delta m$
**Periaate:** Jokainen fissio kuluttaa yhden uraani-235-ytimen. Vapautuva energia vastaa massavajetta. Massavaje tarkoittaa, että reaktiotuotteiden massa on pienempi kuin lähtöaineiden massa (luvut *Massavaje ja ytimen sidosenergia* ja *Fissio, fuusio ja ydinvoima*).
**Kaava:** $m = n t\,m_\text{U}$ ja $E = \Delta m\,c^2$, joten $\Delta m = \dfrac{P_\text{l}t}{c^2}$
**Muunnokset:** $m_\text{U} = 235\,\text{u} = 235 \cdot 1{,}661 \cdot 10^{-27}\,\text{kg} = 3{,}903 \cdot 10^{-25}\,\text{kg}$
**Sijoitus:** $nt = 1{,}342 \cdot 10^{20}\,\tfrac{1}{\text{s}} \cdot 3{,}156 \cdot 10^{7}\,\text{s} = 4{,}236 \cdot 10^{27}$, joten $m = 4{,}236 \cdot 10^{27} \cdot 3{,}903 \cdot 10^{-25}\,\text{kg} = 1653\,\text{kg}$. $\Delta m = \dfrac{4300 \cdot 10^{6}\,\tfrac{\text{J}}{\text{s}} \cdot 3{,}156 \cdot 10^{7}\,\text{s}}{(2{,}998 \cdot 10^{8}\,\text{m/s})^2} = \dfrac{1{,}357 \cdot 10^{17}\,\text{J}}{8{,}988 \cdot 10^{16}\,\tfrac{\text{m}^2}{\text{s}^2}} = 1{,}51\,\text{kg}$
**Vastaus:** Uraani-235:tä fissioituu vuodessa noin $1650\,\text{kg}$. Massaa muuttuu energiaksi noin $1{,}51\,\text{kg}$. Vastauksissa on kolme merkitsevää numeroa kuten tehoissa.
**Järkevyys:** Uraanin massasta muuttuu energiaksi vain $1{,}51 : 1653 \approx 0{,}09\,\%$. Sama tulos saadaan, kun $200\,\text{MeV}$ jaetaan uraaniatomin lepoenergialla $235 \cdot 931{,}5\,\text{MeV}$. Loput massasta jää fissiotuotteiksi ja neutroneiksi, koska nukleonien määrä säilyy.

### c)
**Annettu:** $P_\text{l} = 4300\,\text{MW}$, $P_\text{s} = 1600\,\text{MW}$, meriveden ominaislämpökapasiteetti $c_\text{v} = 4190\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}}$, lämpeneminen $\Delta T = 11\,\text{K}$
**Kysytty:** meriveden massavirta $\tfrac{m}{t}$ eli kuinka monta kilogrammaa vettä kulkee sekunnissa
**Periaate:** Energia säilyy. Reaktorin lämpötehosta se osa, josta ei tule sähköä, siirtyy lauhduttimessa meriveteen (luku *Energiantuotanto ja voimalaitosten hyötysuhde*). Veden lämpenemiseen tarvitaan lämpö $Q = c_\text{v}m\Delta T$ (luku *Sisäenergia, lämpömäärä ja energian säilyminen*).
**Kaava:** $P_\text{l} - P_\text{s} = \dfrac{Q}{t} = c_\text{v}\dfrac{m}{t}\Delta T$, joten $\dfrac{m}{t} = \dfrac{P_\text{l} - P_\text{s}}{c_\text{v}\Delta T}$
**Muunnokset:** $4300\,\text{MW} - 1600\,\text{MW} = 2700\,\text{MW} = 2700 \cdot 10^{6}\,\text{W}$
**Sijoitus:** $\dfrac{m}{t} = \dfrac{2700 \cdot 10^{6}\,\tfrac{\text{J}}{\text{s}}}{4190\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}} \cdot 11\,\text{K}} = 58\,581\,\tfrac{\text{kg}}{\text{s}}$
**Vastaus:** Merivettä on pumpattava noin $5{,}9 \cdot 10^{4}\,\tfrac{\text{kg}}{\text{s}}$. Vastauksessa on kaksi merkitsevää numeroa kuten lämpenemisessä $11\,\text{K}$.
**Järkevyys:** Se on noin $59\,\text{m}^3$ sekunnissa. Niin paljon vettä virtaa keskikokoisessa joessa. Suuren ydinvoimalan jäähdytysvettä on todella näin paljon. Talvella lämpö näkyy niin, että voimalan edessä on sulaa vettä.

### d)
**Annettu:** sähköteho $P_\text{s} = 1600\,\text{MW}$, $t = 1\,\text{a} = 3{,}156 \cdot 10^{7}\,\text{s}$, kivihiilen lämpöarvo $H = 24\,\tfrac{\text{MJ}}{\text{kg}}$, hiilivoimalan hyötysuhde $\eta_\text{h} = 40\,\%$
**Kysytty:** vuodessa poltettavan kivihiilen massa $m_\text{h}$
**Periaate:** Hiilivoimala tuottaa saman sähköenergian. Polttoaineen energiasta vain $40\,\%$ muuttuu kuitenkin sähköksi (luku *Energiantuotanto ja voimalaitosten hyötysuhde*). Polttoaineen energia on lämpöarvo kertaa massa (luku *Polttoaineet ja lämpöarvo*).
**Kaava:** $E_\text{s} = P_\text{s}t$, $\eta_\text{h}Hm_\text{h} = E_\text{s}$, joten $m_\text{h} = \dfrac{P_\text{s}t}{\eta_\text{h}H}$
**Muunnokset:** $1600\,\text{MW} = 1600 \cdot 10^{6}\,\text{W}$, $24\,\tfrac{\text{MJ}}{\text{kg}} = 24 \cdot 10^{6}\,\tfrac{\text{J}}{\text{kg}}$ ja lopuksi $1\,\text{t} = 1000\,\text{kg}$
**Sijoitus:** $E_\text{s} = 1600 \cdot 10^{6}\,\tfrac{\text{J}}{\text{s}} \cdot 3{,}156 \cdot 10^{7}\,\text{s} = 5{,}050 \cdot 10^{16}\,\text{J}$, joten $m_\text{h} = \dfrac{5{,}050 \cdot 10^{16}\,\text{J}}{0{,}40 \cdot 24 \cdot 10^{6}\,\tfrac{\text{J}}{\text{kg}}} = 5{,}26 \cdot 10^{9}\,\text{kg} = 5{,}26 \cdot 10^{6}\,\text{t}$
**Vastaus:** Hiilivoimala polttaisi vuodessa noin $5{,}3 \cdot 10^{6}\,\text{t}$ eli viisi miljoonaa tonnia kivihiiltä. Vastauksessa on kaksi merkitsevää numeroa kuten lämpöarvossa ja hyötysuhteessa.
**Järkevyys:** Määrä on noin kolme miljoonaa kertaa fissioituvan uraani-235:n massa. Syy on se, että yksi fissio vapauttaa noin $200\,\text{MeV}$, mutta yhden hiiliatomin palaminen vapauttaa vain muutaman elektronivoltin. Se on noin $14\,000$ tonnia päivässä eli satoja junavaunullisia.

### Yleisiä virheitä
- a-kohdassa hyötysuhde lasketaan väärin päin, $\tfrac{4300}{1600}$, tai megaelektronivoltteja ei muunneta jouleiksi.
- b-kohdassa massaksi otetaan $\Delta m$. Silloin väitetään, että koko polttoaine muuttuu energiaksi. Joskus $\Delta m$ lasketaan sähkötehosta eikä lämpötehosta.
- c-kohdassa merivedelle siirtyväksi tehoksi otetaan koko lämpöteho $4300\,\text{MW}$ tai sähköteho $1600\,\text{MW}$.
- d-kohdassa hyötysuhteella kerrotaan, vaikka pitäisi jakaa. Silloin hiiltä tulee $6{,}25$-kertaisesti liian vähän. Joskus kilogrammoja ei muunneta tonneiksi.

## fy9-moderni-s7

### a)
**Kysytty:** miten fuusioreaktio saatiin aikaan ja mitä aineiston kaksi energiaa tarkoittavat
**Periaate:** Fuusiossa kevyet ytimet yhdistyvät raskaammaksi ytimeksi, ja energiaa vapautuu. Ytimillä on positiivinen varaus, joten ne hylkivät toisiaan. Siksi ne pääsevät yhdistymään vain hyvin kuumassa ja tiheässä aineessa (luku *Fissio, fuusio ja ydinvoima*).
**Mallivastaus:** Aineiston mukaan (Yle Uutiset 12.12.2022, tarkistettu 16.11.2026) koe tehtiin Lawrence Livermoren kansallisessa laboratoriossa Kaliforniassa. Suurten laserien säteet kohdistettiin yhteen pisteeseen, jossa polttoaine oli. Laserien tuoma energia kuumensi polttoaineen. Silloin polttoaineen ytimet yhdistyivät raskaammiksi ytimiksi: syntyi heliumia, ja energiaa vapautui.

Energia $3{,}15\,\text{MJ}$ vapautui fuusioreaktiossa. Energia $2{,}05\,\text{MJ}$ käytettiin kokeessa reaktion käynnistämiseen. Se on energia, jonka laserit toivat polttoaineeseen. Artikkelin korjausmerkinnän mukaan siinä ei ole mukana energiaa, joka kului laserien toimintaan.

### b)
**Annettu:** fuusiossa vapautunut energia $E_\text{f} = 3{,}15\,\text{MJ}$, laserien polttoaineeseen tuoma energia $E_\text{l} = 2{,}05\,\text{MJ}$ (aineisto, tarkistettu 16.11.2026)
**Kysytty:** energioiden suhde $\tfrac{E_\text{f}}{E_\text{l}}$ ja erotus $\Delta E$ sekä niiden tulkinta
**Periaate:** Suhde kertoo, kuinka moninkertainen vapautunut energia on tuotuun energiaan verrattuna. Erotus kertoo, kuinka paljon enemmän energiaa polttoaineesta vapautui kuin siihen tuotiin. Molemmat koskevat samaa systeemiä eli polttoainetta.
**Kaava:** $\dfrac{E_\text{f}}{E_\text{l}}$ ja $\Delta E = E_\text{f} - E_\text{l}$
**Muunnokset:** Muunnoksia ei tarvita, koska molemmat energiat ovat megajouleina.
**Sijoitus:** $\dfrac{E_\text{f}}{E_\text{l}} = \dfrac{3{,}15\,\text{MJ}}{2{,}05\,\text{MJ}} = 1{,}537$ ja $\Delta E = 3{,}15\,\text{MJ} - 2{,}05\,\text{MJ} = 1{,}10\,\text{MJ}$
**Vastaus:** Energioiden suhde on noin $1{,}54$, ja erotus on $1{,}10\,\text{MJ}$. Vastauksissa on kolme merkitsevää numeroa kuten aineiston energioissa. Fuusiossa vapautui siis noin puolitoistakertainen energia. Se on $1{,}10\,\text{MJ}$ enemmän kuin laserit toivat polttoaineeseen. Suhde on suurempi kuin $1$. Juuri se oli kokeen uusi tulos.
**Järkevyys:** Erotus $1{,}10\,\text{MJ}$ on noin $54\,\%$ energiasta $2{,}05\,\text{MJ}$. Tämä vastaa suhdetta $1{,}54$. Suhteella ei ole yksikköä, koska megajoulet supistuvat.

### c)
**Annettu:** lämpömäärä $Q = 3{,}15\,\text{MJ}$, alkulämpötila $20\,{}^\circ\text{C}$, loppulämpötila $100\,{}^\circ\text{C}$, veden ominaislämpökapasiteetti $c_\text{v} = 4{,}19\,\tfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$
**Kysytty:** veden massa $m$ ja se, pitääkö artikkelin vertailu paikkansa
**Periaate:** Vesi lämpenee, mutta sen olomuoto ei muutu. Silloin veden vastaanottama lämpömäärä on $Q = c_\text{v}m\Delta T$ (luku *Aineen lämpeneminen ja jäähtyminen*). Oletetaan, että koko energia siirtyy veteen. Kiehauttaminen tarkoittaa, että vesi lämmitetään kiehumispisteeseen. Höyrystymistä ei siis lasketa mukaan.
**Kaava:** $Q = c_\text{v}m\Delta T$, joten $m = \dfrac{Q}{c_\text{v}\Delta T}$
**Muunnokset:** $3{,}15\,\text{MJ} = 3{,}15 \cdot 10^{6}\,\text{J}$, $4{,}19\,\tfrac{\text{kJ}}{\text{kg}\cdot\text{K}} = 4190\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}}$ ja $\Delta T = 100\,{}^\circ\text{C} - 20\,{}^\circ\text{C} = 80\,{}^\circ\text{C} = 80\,\text{K}$
**Sijoitus:** $$
\begin{aligned}
m &= \dfrac{3{,}15 \cdot 10^{6}\,\text{J}}{4190\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}} \cdot 80\,\text{K}} \\
&= \dfrac{3{,}15 \cdot 10^{6}\,\text{J}}{335\,200\,\tfrac{\text{J}}{\text{kg}}} \\
&= 9{,}397\,\text{kg}
\end{aligned}
$$
**Vastaus:** Energia lämmittää kiehumispisteeseen noin $9{,}4\,\text{kg}$ vettä. Se on noin $9{,}4$ litraa. Vastauksessa on kaksi merkitsevää numeroa, koska lämpötilaerossa $80\,\text{K}$ on kaksi merkitsevää numeroa. Artikkelin vertailu pitää paikkansa: määrä on muutama kattilallinen, esimerkiksi kolme kolmen litran kattilallista.
**Järkevyys:** Yhden litran lämmittämiseen tarvitaan $335\,200\,\text{J} \approx 0{,}34\,\text{MJ}$. Siksi $3{,}15\,\text{MJ}$ riittää noin yhdeksään litraan. Kokeen energia on arjen mittakaavassa pieni, vaikka tulos oli tieteellisesti merkittävä.

### d)
**Kysytty:** miksi tulos ei osoita, että koko koelaitteisto tuotti enemmän energiaa kuin kulutti, ja kuinka paljon sähköenergiaa vapautuneesta energiasta saataisiin lämpövoimalan hyötysuhteella
**Periaate:** Energiatase riippuu siitä, miten systeemi rajataan (luku *Termodynaaminen systeemi, tilanmuuttujat ja lämpötila*). Laitteen hyötysuhde on hyödyksi saadun energian ja laitteen ottaman energian suhde (luku *Hyötysuhde*). Lämpövoimala muuttaa sähköksi vain osan energiasta, jonka se saa lämpönä (luku *Energiantuotanto ja voimalaitosten hyötysuhde*).
**Mallivastaus:** Vertailu $3{,}15\,\text{MJ} > 2{,}05\,\text{MJ}$ koskee vain polttoainetta. Polttoaineesta vapautui enemmän energiaa kuin laserit siihen toivat. Aineiston mukaan luvussa $2{,}05\,\text{MJ}$ ei ole mukana energiaa, joka kului laserien toimintaan.

Rajataan nyt systeemiksi koko koelaitteisto. Sen ottama energia on verkosta otettu sähköenergia $E_\text{v} \approx 300\,\text{MJ}$. Silloin $$
\begin{aligned}
\dfrac{E_\text{f}}{E_\text{v}} &= \dfrac{3{,}15\,\text{MJ}}{300\,\text{MJ}} \\
&= 0{,}0105 \approx 1\,\%
\end{aligned}
$$ Fuusiossa vapautui siis vain noin sadasosa energiasta, jonka laitteisto otti verkosta.

Polttoaineeseen päätyi laserien ottamasta energiasta vain $\dfrac{2{,}05\,\text{MJ}}{300\,\text{MJ}} \approx 0{,}7\,\%$. Loppu kasvatti laitteiston ja ympäristön sisäenergiaa.

Lisäksi vapautunutta energiaa ei muutettu sähköksi. Oletetaan, että energia otettaisiin talteen lämpönä ja lämpövoimala muuttaisi siitä kolmasosan sähköksi. Silloin sähköä saataisiin noin $\tfrac{1}{3} \cdot 3{,}15\,\text{MJ} = 1{,}05\,\text{MJ}$. Se on noin $0{,}35\,\%$ eli alle puoli prosenttia energiasta, joka otettiin verkosta.

Koko laitteisto kulutti siis noin satakertaisen määrän energiaa fuusiossa vapautuneeseen verrattuna. Voimalassa fuusiosta saadun sähköenergian pitäisi olla selvästi suurempi kuin sähköenergia, jonka laitteisto ottaa. Lisäksi laukauksia pitäisi toistaa jatkuvasti.

### e)
**Kysytty:** mitä keksityssä otsikossa pitäisi täsmentää ja miksi tulos ei riko energian säilymistä
**Periaate:** Energia säilyy: sitä ei synny tyhjästä, eikä se häviä (luku *Energialajit ja energian säilyminen*). Ydinreaktiossa vapautuva energia vastaa massan pienenemistä, $E = \Delta m c^2$ (luvut *Massavaje ja ytimen sidosenergia* ja *Fissio, fuusio ja ydinvoima*). Kun väitettä arvioidaan, tarkistetaan, mitä systeemiä ja mitä energioita se koskee.
**Mallivastaus:** Otsikossa on kolme asiaa, jotka pitää täsmentää. Ensimmäinen asia: kyseessä ei ole voimala vaan yksittäinen laboratoriokoe. Sähköä ei tuotettu lainkaan. Aineiston mukaan sähköverkkoon kytketty fuusiovoimala on vielä vuosikymmenten päässä.

Toinen asia: ”enemmän kuin kuluttaa” pätee vain polttoaineen energiataseeseen. Polttoaineesta vapautui $3{,}15\,\text{MJ}$, kun laserit toivat siihen $2{,}05\,\text{MJ}$. Koko laitteisto kulutti moninkertaisesti enemmän energiaa kuin fuusiossa vapautui (d-kohta).

Kolmas asia: sana ”jo” antaa ymmärtää, että tuotanto olisi jatkuvaa. Kyse oli kuitenkin yhdestä laukauksesta.

Artikkelin oma korjausmerkintä on esimerkki samasta täsmennyksestä. Otsikkoa ja tekstiä muutettiin 13.12.2022, jotta lukija ei luulisi, että laserien energia on mukana luvussa $2{,}05\,\text{MJ}$. Täsmällisempi otsikko olisi esimerkiksi ”Fuusiokokeessa polttoaineesta vapautui ensi kertaa enemmän energiaa kuin laserit siihen toivat”.

Tulos ei riko energian säilymistä. Ylimääräinen $1{,}10\,\text{MJ}$ ei synny tyhjästä. Fuusiossa syntyvät ytimet ovat lujemmin sidottuja kuin lähtöytimet. Siksi reaktiotuotteiden massa on pienempi kuin lähtöaineiden massa. Vapautunut energia vastaa massan pienenemistä $$
\begin{aligned}
\Delta m &= \dfrac{E_\text{f}}{c^2} \\
&= \dfrac{3{,}15 \cdot 10^{6}\,\text{J}}{(2{,}998 \cdot 10^{8}\,\text{m/s})^2} \\
&\approx 3{,}5 \cdot 10^{-11}\,\text{kg}
\end{aligned}
$$ Se on noin $35$ nanogrammaa.

### Yleisiä virheitä
- a-kohdassa energiat luetellaan, mutta ei kerrota, kumpi vapautui fuusiossa ja kumpi tuotiin polttoaineeseen.
- b-kohdassa suhde lasketaan toisin päin, $\tfrac{2{,}05}{3{,}15} \approx 0{,}651$. Silti se tulkitaan niin, että energiaa vapautui $0{,}65$-kertaisesti.
- c-kohdassa megajouleja tai kilojouleja ei muunneta jouleiksi. Joskus lämpötilan muutokseksi otetaan $100\,\text{K}$ tai $373\,\text{K}$.
- d-kohdassa todetaan vain, että laserit kuluttavat energiaa. Vapautunutta energiaa ei verrata energiaan, joka otettiin verkosta.
- e-kohdassa väitetään, että fuusio ”luo” energiaa. Joskus otsikko hylätään kokonaan vääränä, eikä kerrota, mikä kokeen tuloksessa pitää paikkansa.

### Hyväksytään myös
- b-kohdassa suhde toisin päin, $\tfrac{E_\text{l}}{E_\text{f}} \approx 0{,}651$, kun se on tulkittu oikein: polttoaineeseen tuotu energia oli noin $65\,\%$ vapautuneesta energiasta.
- c-kohdassa lämpötilan muutos suoraan celsiusasteina, $\Delta T = 80\,{}^\circ\text{C}$. Lämpötilaero on sama kelvineinä ja celsiusasteina.
- c-kohdassa vastaus kolmella merkitsevällä numerolla, $9{,}40\,\text{kg}$, kun lämpötilat on tulkittu tarkoiksi arvoiksi.

## fy9-moderni-s8

### a)
**Annettu:** kuvaaja annosnopeudesta $\dot{H}$ seinän paksuuden $d$ funktiona ja malli $\dot{H} = \dot{H}_0\,e^{-\mu d}$
**Kysytty:** vaimennuskerroin $\mu$
**Periaate:** Gammasäteily vaimenee aineessa eksponentiaalisesti. Jokainen yhtä suuri lisäys seinän paksuuteen pienentää annosnopeutta samalla kertoimella (luku *Säteilyannos ja säteilyturvallisuus Suomessa*). Kerroin $\mu$ ratkaistaan kahden kuvaajan pisteen avulla.
**Kuvaajan lukeminen:** Kuvaajalta luetaan kaksi pistettä, jotka ovat kaukana toisistaan: $(0\,\text{cm};\ 80\,\mu\text{Sv/h})$ ja $(10\,\text{cm};\ 20\,\mu\text{Sv/h})$. Ensimmäinen on annosnopeus ilman seinää, $\dot{H}_0 = 80\,\mu\text{Sv/h}$.
**Kaava:** $\dot{H} = \dot{H}_0\,e^{-\mu d}$, joten $\dfrac{\dot{H}_0}{\dot{H}} = e^{\mu d}$ ja $\mu = \dfrac{\ln(\dot{H}_0 / \dot{H})}{d}$
**Muunnokset:** Muunnoksia ei tarvita. Paksuus on senttimetreinä ja annosnopeudet ovat mikrosieverteinä tunnissa. Kertoimen $\mu$ yksikkö on $1/\text{cm}$.
**Sijoitus:** $$
\begin{aligned}
\mu &= \dfrac{\ln(80\,\mu\text{Sv/h} : 20\,\mu\text{Sv/h})}{10\,\text{cm}} \\
&= \dfrac{\ln 4}{10\,\text{cm}} \\
&= \dfrac{1{,}386}{10\,\text{cm}} \\
&\approx 0{,}14\,\dfrac{1}{\text{cm}}
\end{aligned}
$$
**Vastaus:** $\mu \approx 0{,}14\,\dfrac{1}{\text{cm}}$. Tuloksessa on kaksi merkitsevää numeroa, kuten kuvaajasta luetuissa arvoissa. Seuraavissa kohdissa käytetään tarkempaa arvoa $\mu = 0{,}1386\,\dfrac{1}{\text{cm}}$. Silloin pyöristys ei kasva.
**Järkevyys:** Kun $d = 1/\mu \approx 7{,}2\,\text{cm}$, annosnopeus on pienentynyt alkuarvostaan osuuteen $1/e \approx 0{,}37$. Puoliintumispaksuus on $\dfrac{\ln 2}{\mu} \approx 5{,}0\,\text{cm}$. Kuvaajassa annosnopeus on kohdassa $5\,\text{cm}$ noin $40\,\mu\text{Sv/h}$ eli puolet alkuarvosta. Se sopii tulokseen.

### b)
**Annettu:** $\dot{H}_0 = 80\,\mu\text{Sv/h}$, $\mu = 0{,}1386\,\dfrac{1}{\text{cm}}$ ja $d = 18\,\text{cm}$
**Kysytty:** annosnopeus $\dot{H}$ seinän takana
**Periaate:** Malli $\dot{H} = \dot{H}_0\,e^{-\mu d}$ pätee koko kuvaajan alueella (luku *Säteilyannos ja säteilyturvallisuus Suomessa*). Paksuus $18\,\text{cm}$ on kuvaajan alueella, joten mallia voi käyttää suoraan.
**Kaava:** $\dot{H} = \dot{H}_0\,e^{-\mu d}$
**Muunnokset:** Muunnoksia ei tarvita. Eksponentilla $\mu d$ ei ole yksikköä.
**Sijoitus:** $$
\begin{aligned}
\dot{H} &= 80\,\mu\text{Sv/h} \cdot e^{-0{,}1386\,\text{1/cm} \cdot 18\,\text{cm}} \\
&= 80\,\mu\text{Sv/h} \cdot e^{-2{,}495} \\
&= 80\,\mu\text{Sv/h} \cdot 0{,}0825 \\
&\approx 6{,}6\,\mu\text{Sv/h}
\end{aligned}
$$
**Vastaus:** $\dot{H} \approx 6{,}6\,\mu\text{Sv/h}$. Tuloksessa on kaksi merkitsevää numeroa, kuten annosnopeudessa $80\,\mu\text{Sv/h}$ ja paksuudessa $18\,\text{cm}$.
**Järkevyys:** Seinä on $18\,\text{cm} : 5{,}0\,\text{cm} = 3{,}6$ puoliintumispaksuutta. Annosnopeus on $80 \cdot 0{,}5^{3{,}6} \approx 6{,}6\,\mu\text{Sv/h}$. Se on kuvaajalla kohtien $15\,\text{cm}$ ($10\,\mu\text{Sv/h}$) ja $20\,\text{cm}$ ($5{,}0\,\mu\text{Sv/h}$) välissä, kuten pitääkin.

### c)
**Annettu:** $\dot{H} = 6{,}6\,\mu\text{Sv/h}$ b-kohdasta, oleskelu $1{,}5\,\text{h}$ työpäivässä ja $220$ työpäivää, enimmäisannos $1{,}0\,\text{mSv}$ vuodessa
**Kysytty:** vuosiannos $H$ ja sen vertailu enimmäisannokseen
**Periaate:** Kun annosnopeus on vakio, annos on annosnopeus kerrottuna oleskeluajalla (luku *Säteilyannos ja säteilyturvallisuus Suomessa*).
**Kaava:** $H = \dot{H}\,t$, missä $t = 1{,}5\,\text{h} \cdot 220$
**Muunnokset:** $1\,\text{mSv} = 1000\,\mu\text{Sv}$.
**Sijoitus:** $$
\begin{aligned}
t &= 1{,}5\,\text{h} \cdot 220 \\
&= 330\,\text{h}
\end{aligned}
$$ ja $$
\begin{aligned}
H &= 6{,}6\,\mu\text{Sv/h} \cdot 330\,\text{h} \\
&\approx 2180\,\mu\text{Sv} \\
&\approx 2{,}2\,\text{mSv}
\end{aligned}
$$
**Vastaus:** Henkilön vuosiannos on noin $2{,}2\,\text{mSv}$. Se on yli kaksi kertaa niin suuri kuin enimmäisannos $1{,}0\,\text{mSv}$. Enimmäisannos ylittyy, joten seinä on liian ohut.
**Järkevyys:** Oleskeluaika on $330\,\text{h}$ eli noin $4\,\%$ vuoden tunneista. Annosnopeus on noin $6{,}6\,\mu\text{Sv/h}$. Annos on millisievertien luokkaa. Se sopii tällaisen seinän taakse.

### d)
**Annettu:** $\dot{H}_0 = 80\,\mu\text{Sv/h}$, $\mu = 0{,}1386\,\dfrac{1}{\text{cm}}$, $t = 330\,\text{h}$ ja enimmäisannos $1{,}0\,\text{mSv}$
**Kysytty:** pienin seinän paksuus $d$, jolla vuosiannos ei ylitä rajaa
**Periaate:** Suurin sallittu annosnopeus on enimmäisannos jaettuna oleskeluajalla. Seinän paksuus ratkaistaan sen avulla eksponentiaalisesta mallista (luku *Säteilyannos ja säteilyturvallisuus Suomessa*).
**Kaava:** $\dot{H}_\text{max} = \dfrac{H_\text{max}}{t}$. Ehto $\dot{H}_0\,e^{-\mu d} = \dot{H}_\text{max}$ antaa $d = \dfrac{\ln(\dot{H}_0 / \dot{H}_\text{max})}{\mu}$
**Muunnokset:** $1{,}0\,\text{mSv} = 1000\,\mu\text{Sv}$.
**Sijoitus:** $$
\begin{aligned}
\dot{H}_\text{max} &= \dfrac{1000\,\mu\text{Sv}}{330\,\text{h}} \\
&= 3{,}03\,\mu\text{Sv/h}
\end{aligned}
$$ ja $$
\begin{aligned}
d &= \dfrac{\ln(80\,\mu\text{Sv/h} : 3{,}03\,\mu\text{Sv/h})}{0{,}1386\,\text{1/cm}} \\
&= \dfrac{3{,}273}{0{,}1386\,\text{1/cm}} \\
&= 23{,}6\,\text{cm}
\end{aligned}
$$
**Vastaus:** Seinän pitää olla vähintään $24\,\text{cm}$ paksu. Tulos pyöristetään ylöspäin. Paksuus $23\,\text{cm}$ antaisi annosnopeuden $3{,}3\,\mu\text{Sv/h}$ ja annoksen, joka on yli $1{,}0\,\text{mSv}$. Tuloksessa on kaksi merkitsevää numeroa kuten lähtötiedoissa.
**Järkevyys:** Paksuus $24\,\text{cm}$ on kuvaajan alueella, koska kuvaaja päättyy kohtaan $25\,\text{cm}$. Kuvaajalla annosnopeus on siinä noin $2{,}9\,\mu\text{Sv/h}$. Se on alle rajan $3{,}03\,\mu\text{Sv/h}$. Seinän pitää olla paksumpi kuin nykyinen $18\,\text{cm}$, koska nykyisen seinän takana annos ylittää rajan.
**Oletukset:** Malli ei ota sirontaa huomioon. Seinästä ja ympäristöstä sironnut säteily antaa lisäannoksen, joten todellinen annosnopeus on laskettua suurempi. Tulos on liian pieni myös, jos lähde vaihdetaan vahvempaan tai oleskeluaika pitenee. Siksi oikea seinä kannattaa tehdä tulosta paksummaksi, esimerkiksi $25\,\text{cm}$ tai enemmän.

### Yleisiä virheitä
- a-kohdassa suhteesta ei oteta logaritmia vaan lasketaan pelkkä osamäärä: $\mu = \dfrac{4}{10\,\text{cm}} = 0{,}40\,\text{1/cm}$. Toinen virhe on kääntää suhde ylösalaisin. Silloin $\mu$ tulee negatiiviseksi.
- b-kohdassa annosnopeus lasketaan lineaarisesti: $80\,\mu\text{Sv/h} - 18 \cdot 3{,}0\,\mu\text{Sv/h}$. Tai $e$:n eksponentin etumerkki unohdetaan.
- c-kohdassa annosnopeus kerrotaan vain yhden työpäivän ajalla $1{,}5\,\text{h}$. Tai $\mu\text{Sv}$ ja $\text{mSv}$ sekoitetaan: $6{,}6 \cdot 330 = 2178\,\text{mSv}$.
- d-kohdassa vuosiraja $1{,}0\,\text{mSv}$ käytetään annosnopeutena $1{,}0\,\mu\text{Sv/h}$. Silloin paksuudeksi tulee $31{,}6\,\text{cm}$. Se on väärä arvo kuvaajan ulkopuolella.

### Hyväksytään myös
- a-kohdassa kaksi muuta kaukana toisistaan olevaa kuvaajan pistettä antaa saman tuloksen. Esimerkiksi $(0\,\text{cm};\ 80\,\mu\text{Sv/h})$ ja $(15\,\text{cm};\ 10\,\mu\text{Sv/h})$ antavat $$
\begin{aligned}
\mu &= \dfrac{\ln 8}{15\,\text{cm}} \\
&= 0{,}139\,\text{1/cm}
\end{aligned}
$$.
- b-kohdassa puoliintumispaksuuden avulla: $$
\begin{aligned}
\dot{H} &= 80\,\mu\text{Sv/h} \cdot 0{,}5^{18/5{,}0} \\
&\approx 6{,}6\,\mu\text{Sv/h}
\end{aligned}
$$.
- d-kohdassa paksuus voidaan lukea suoraan kuvaajalta kohdasta, jossa annosnopeus on $3{,}0\,\mu\text{Sv/h}$, jos luku on noin $24\,\text{cm}$.

## fy9-moderni-s9

### a)
**Annettu:** kuvaaja galaksien etääntymisnopeudesta $v$ etäisyyden $d$ funktiona ja origon kautta kulkeva sovitettu suora; Hubblen laki $v = H_0\,d$
**Kysytty:** Hubblen vakio $H_0$
**Periaate:** Hubblen lain mukaan etääntymisnopeus on suoraan verrannollinen etäisyyteen. Siksi suora kulkee origon kautta, ja sen kulmakerroin on $H_0$ (luku *Maailmankaikkeuden kehitys*).
**Kuvaajan lukeminen:** Suoralta luetaan kaksi pistettä, jotka ovat kaukana toisistaan: origo $(0\,\text{Mpc};\ 0\,\text{km/s})$ ja ruudukon piste $(250\,\text{Mpc};\ 18\,000\,\text{km/s})$.
**Kaava:** $H_0 = \dfrac{v}{d} = \dfrac{v_2 - v_1}{d_2 - d_1}$
**Muunnokset:** Muunnoksia ei tarvita. Yksiköt $\text{km/s}$ ja $\text{Mpc}$ ovat Hubblen vakion tavallinen yksikkö.
**Sijoitus:** $$
\begin{aligned}
H_0 &= \dfrac{18\,000\,\text{km/s} - 0\,\text{km/s}}{250\,\text{Mpc} - 0\,\text{Mpc}} \\
&= 72\,\dfrac{\text{km/s}}{\text{Mpc}}
\end{aligned}
$$
**Vastaus:** $H_0 = 72\,\dfrac{\text{km/s}}{\text{Mpc}}$. Tuloksessa on kaksi merkitsevää numeroa, kuten ruudukon pisteen arvoissa.
**Järkevyys:** Galaksi, joka on $1\,\text{Mpc}$ päässä, etääntyisi vain nopeudella $72\,\text{km/s}$. Se on hidasta avaruuden mittakaavassa. Kuvaajan pisteet ovat suoran lähellä, joten kulmakerroin kuvaa koko aineistoa.

### b)
**Annettu:** $v = 8400\,\text{km/s}$ ja $H_0 = 72\,\dfrac{\text{km/s}}{\text{Mpc}}$ a-kohdasta
**Kysytty:** galaksin etäisyys $d$
**Periaate:** Hubblen laki $v = H_0\,d$ pätee myös uudelle galaksille. Etäisyys ratkaistaan siitä (luku *Maailmankaikkeuden kehitys*).
**Kaava:** $d = \dfrac{v}{H_0}$
**Muunnokset:** Muunnoksia ei tarvita. Yksiköt $\text{km/s}$ supistuvat, ja jäljelle jää $\text{Mpc}$.
**Sijoitus:** $$
\begin{aligned}
d &= \dfrac{8400\,\text{km/s}}{72\,\tfrac{\text{km/s}}{\text{Mpc}}} \\
&= 116{,}7\,\text{Mpc}
\end{aligned}
$$
**Vastaus:** $d \approx 1{,}2 \cdot 10^{2}\,\text{Mpc}$ eli noin $120\,\text{Mpc}$. Tuloksessa on kaksi merkitsevää numeroa, koska Hubblen vakio on annettu kahden numeron tarkkuudella.
**Järkevyys:** Etäisyys $117\,\text{Mpc}$ on kuvaajan alueella. Kuvaajan suora antaa etäisyydellä $120\,\text{Mpc}$ nopeuden noin $8600\,\text{km/s}$. Se on lähellä annettua nopeutta $8400\,\text{km/s}$, joten tulos on oikean suuruinen.

### c)
**Annettu:** $H_0 = 72\,\dfrac{\text{km/s}}{\text{Mpc}}$, $1\,\text{Mpc} = 3{,}086 \cdot 10^{19}\,\text{km}$ ja $1\,\text{a} = 3{,}156 \cdot 10^{7}\,\text{s}$
**Kysytty:** aika $t$, jonka galaksit ovat etääntyneet toisistaan
**Periaate:** Oletetaan, että galaksien väliset etäisyydet ovat kasvaneet nollasta koko ajan samalla nopeudella $v$. Silloin galaksin etäisyys on $d = v\,t$. Hubblen lain mukaan $v = H_0\,d$, joten $t = d / v = 1 / H_0$. Aika on sama kaikille galakseille (luku *Maailmankaikkeuden kehitys*).
**Kaava:** $t = \dfrac{d}{v} = \dfrac{1}{H_0}$
**Muunnokset:** $H_0$ muunnetaan yksikköön $1/\text{s}$. Yksi $\text{Mpc}$ on $3{,}086 \cdot 10^{19}\,\text{km}$, joten $\text{km}$ supistuu.
**Sijoitus:** $$
\begin{aligned}
H_0 &= \dfrac{72\,\text{km/s}}{3{,}086 \cdot 10^{19}\,\text{km}} \\
&= 2{,}333 \cdot 10^{-18}\,\dfrac{1}{\text{s}}
\end{aligned}
$$ ja $$
\begin{aligned}
t &= \dfrac{1}{2{,}333 \cdot 10^{-18}\,\text{1/s}} \\
&= 4{,}286 \cdot 10^{17}\,\text{s}
\end{aligned}
$$ ja vuosina $$
\begin{aligned}
t &= \dfrac{4{,}286 \cdot 10^{17}\,\text{s}}{3{,}156 \cdot 10^{7}\,\text{s/a}} \\
&= 1{,}358 \cdot 10^{10}\,\text{a}
\end{aligned}
$$
**Vastaus:** $t \approx 1{,}4 \cdot 10^{10}\,\text{a}$ eli noin $14$ miljardia vuotta. Tuloksessa on kaksi merkitsevää numeroa, koska $H_0$ on annettu kahdella merkitsevällä numerolla.
**Järkevyys:** Tulos on samaa suuruusluokkaa kuin maailmankaikkeuden iän nykyarvio, noin $14$ miljardia vuotta. Arvio on karkea, koska laajenemisnopeus ei ole pysynyt vakiona. Se antaa silti oikean suuruusluokan.

### d)
**Kysytty:** miksi havainto kaikkien kaukaisten galaksien etääntymisestä ei tee Linnunradasta keskipistettä
**Periaate:** Havainto kertoo etäisyyksien muutoksesta. Se ei kerro paikasta, josta liike alkoi. Laajenevassa avaruudessa Hubblen laki näyttää samalta kaikkialla (luku *Maailmankaikkeuden kehitys*).
**Mallivastaus:** Kuvaajan mukaan nopeus on suoraan verrannollinen etäisyyteen. Kaksi kertaa kauempana oleva galaksi etääntyy kaksi kertaa nopeammin.

Sama suhde havaittaisiin mistä tahansa galaksista katsoen. Jokainen havaitsija näkee kaikkien muiden etääntyvän itsestään, ja hän luulisi olevansa keskipiste. Galaksit eivät liiku avaruuden läpi pois jostain tietystä pisteestä. Avaruus itse laajenee, ja etäisyydet kaikkien galaksien välillä kasvavat samalla tavalla.

Laajenemisella ei siis ole keskipistettä, ja Linnunrata on vain yksi paikka muiden joukossa. Vertauksena toimivat ilmapallon pintaan piirretyt pisteet. Kun palloa täytetään, jokaisesta pisteestä katsoen muut pisteet etääntyvät.

### Yleisiä virheitä
- a-kohdassa kulmakerroin luetaan yhdestä mittauspisteestä eikä suoralta. Tai $H_0$ lasketaan väärin päin: $250 : 18\,000 = 0{,}014$.
- b-kohdassa etäisyys lasketaan kertomalla: $$
\begin{aligned}
d &= v \cdot H_0 \\
&= 8400 \cdot 72 \\
&= 6{,}0 \cdot 10^{5}\,\text{Mpc}
\end{aligned}
$$. Tai tulos annetaan kilometreinä.
- c-kohdassa $H_0$:ta ei muunneta yksikköön $1/\text{s}$. Silloin tulokseksi tulee $1 / 72 = 0{,}014$ ilman järkevää yksikköä. Tai megaparsekit ja kilometrit eivät supistu oikein.
- d-kohdassa sanotaan, että galaksit etääntyvät meistä, joten olemme keskipisteessä. Tai väitetään galaksien liikkuvan avaruuden läpi kuin räjähdyksen sirpaleet.

### Hyväksytään myös
- a-kohdassa kulmakerroin kahdesta muusta suoran pisteestä, jotka ovat kaukana toisistaan. Esimerkiksi $(125\,\text{Mpc};\ 9000\,\text{km/s})$ ja $(250\,\text{Mpc};\ 18\,000\,\text{km/s})$, jos luku on $72\,\tfrac{\text{km/s}}{\text{Mpc}}$.
- c-kohdassa tulos $13{,}6$ miljardia vuotta tai $1{,}36 \cdot 10^{10}\,\text{a}$, kun lopputulos on pyöristetty sopivasti.
- d-kohdassa ilmapallovertaus tai muu vastaava, kun perustelussa on, että laajeneminen näyttää samalta kaikissa paikoissa.
