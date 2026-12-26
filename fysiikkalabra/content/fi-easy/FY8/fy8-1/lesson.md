# Valosähköinen ilmiö ja fotoni

> **Miksi** valolla voi joskus irrottaa elektroneja metallista ja joskus ei?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Kuvitus: laboratorion pöydällä on kaksi lasikupuista elektroskooppia. Niiden päällä on kiiltävä sinkkilevy. Vasemman elektroskoopin yllä pieni ultraviolettilamppu loistaa violettina. Levystä lentää pieniä sinisiä elektroneja, ja elektroskoopin lehdet riippuvat alhaalla. Oikean elektroskoopin yllä suuri punainen lamppu loistaa kirkkaasti. Elektroneja ei kuitenkaan irtoa, ja elektroskoopin lehdet ovat yhä erillään." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy8/fy8-1-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Ydinajatus

### Valo irrottaa elektroneja metallista
Sinkkilevy on varattu negatiiviseksi. Kun levyä valaistaan riittävän lyhytaaltoisella ultraviolettisäteilyllä, levy menettää varauksensa nopeasti. Säteily irrottaa levyn pinnasta elektroneja. Ilmiötä sanotaan **valosähköiseksi ilmiöksi**. Metallissa on paljon elektroneja, jotka liikkuvat vapaasti metallin sisällä. Ne eivät kuitenkaan pääse itsestään ulos metallin pinnan läpi. Pienintä energiaa, jolla elektroni saadaan irti metallista, sanotaan **irrotustyöksi** $W$. Irrotustyö riippuu metallista. Natriumilla se on noin $2{,}4\,\text{eV}$ ja sinkillä noin $4{,}3\,\text{eV}$. Elektronivoltti on energian yksikkö: $1\,\text{eV} = 1{,}602 \cdot 10^{-19}\,\text{J}$. Yksikkö selitetään tarkemmin tämän luvun lopussa.

<svg data-fig="ilmio" viewBox="0 0 600 340" role="img" aria-label="Kaavakuva, ei mittakaavassa: vaakasuora sinkkilevy on kuvan alareunassa. Vasemmalla levyyn osuu neljä punaisen valon fotonia. Aallonpituus on 650 nanometriä. Fotonit ovat aaltoviivanuolia, joissa on merkintä hf. Levystä ei irtoa yhtään elektronia. Oikealla levyyn osuu vain kaksi ultraviolettivalon fotonia. Aallonpituus on 254 nanometriä. Kummankin osumakohdasta lähtee sininen elektroni e miinus. Elektronilla on nopeusnuoli v, jonka päällä on viiva. Nuoli osoittaa ylös ja oikealle. Pystysuora katkoviiva erottaa tilanteet." style="max-width:100%;font-size:24px">
  <image href="pics/fy8/fy8-1-ilmio.webp" x="2.5" y="1.2" width="594.1" height="346.5" preserveAspectRatio="none"/>
  <foreignObject x="233.5" y="303.5" width="133" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{sinkkilevy}$</div></foreignObject>
  <foreignObject x="40" y="13.5" width="158" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{punainen valo}$</div></foreignObject>
  <foreignObject x="40" y="45.5" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$\lambda = 650\,\text{nm}$</div></foreignObject>
  <foreignObject x="35" y="153.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#db0000">$hf$</div></foreignObject>
  <foreignObject x="334" y="13.5" width="220" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{ultraviolettivalo}$</div></foreignObject>
  <foreignObject x="334" y="45.5" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$\lambda = 254\,\text{nm}$</div></foreignObject>
  <foreignObject x="317" y="153.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#7048e8">$hf$</div></foreignObject>
  <foreignObject x="512" y="231.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2">$e^-$</div></foreignObject>
  <foreignObject x="546" y="155.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2">$\overline{v}$</div></foreignObject>
</svg>

### Aaltomalli ei selitä havaintoja
Valo on sähkömagneettista aaltoliikettä. Aallon intensiteetti $I = P/A$ (yksikkö $\text{W/m}^2$) kertoo, kuinka paljon säteilyenergiaa kulkee yhdessä sekunnissa yhden neliömetrin läpi. Pinta on kohtisuorassa aallon kulkusuuntaa vastaan. Kaavassa $P$ on teho ja $A$ on pinta-ala. Aaltomallin mukaan kirkkaamman valon pitäisi siis irrottaa elektroneja helpommin. Sen pitäisi myös antaa elektroneille enemmän liike-energiaa, väristä riippumatta. Himmeällä valolla elektronin pitäisi kerätä energiaa jonkin aikaa ennen irtoamista. Kokeissa 1900-luvun alussa mitattiin tarkasti, kuinka monta elektronia irtoaa ja kuinka suuri niiden liike-energia on. Tulos oli aivan toisenlainen:

- **Kynnys.** Aaltomallin mukaan mikä tahansa valo irrottaisi elektroneja, kun se on tarpeeksi kirkasta. Kokeissa elektroneja ei irtoa lainkaan, jos valon taajuus on liian pieni. Valo voi olla kuinka kirkasta tahansa.
- **Viive.** Aaltomallin mukaan himmeällä valolla irtoaminen alkaisi viiveellä. Kokeissa elektroneja irtoaa heti, kun valo osuu levyyn. Näin käy himmeälläkin valolla.
- **Intensiteetti.** Aaltomallin mukaan kirkkaampi valo antaisi elektroneille enemmän liike-energiaa. Kokeissa kirkkaampi samanvärinen valo irrottaa sekunnissa enemmän elektroneja, mutta niiden suurin liike-energia pysyy samana.
- **Taajuus.** Kokeissa elektronien suurin liike-energia kasvaa, kun valon taajuus kasvaa. Aaltomallissa taajuudella ei ole tällaista merkitystä.

### Fotoni: valon energiakvantti
Albert Einstein selitti havainnot vuonna 1905. Valon energia ei jakaudu tasaisesti aaltoon. Se on pakkautunut erillisiksi annoksiksi eli **kvanteiksi**. Valon kvanttia sanotaan **fotoniksi**. Yhden fotonin energia on $E = hf$. Tässä $f$ on valon taajuus ja $h$ on **Planckin vakio**. Fotoni luovuttaa koko energiansa yhdelle elektronille kerralla. Tavallisessa valossa elektroni ei ehdi kerätä energiaa usealta fotonilta. Jos $hf < W$, tavallisella valolla elektroni ei irtoa, vaikka fotoneja tulisi kuinka paljon tahansa. Vain hyvin voimakkaissa laserpulsseissa elektroni voi saada energiaa usealta fotonilta yhtä aikaa. Jos $hf > W$, elektroni voi irrota. Ylimääräinen energia jää elektronille liike-energiaksi.

<svg data-fig="energia" viewBox="0 0 600 304" role="img" aria-label="Energiakaavio mittakaavassa natriumille. Alempi vaakaviiva on energia, joka metallin heikoimmin sidotulla elektronilla on. Ylempi viiva on 2,36 elektronivolttia korkeammalla. Se on energia, jolla elektroni juuri pääsee irti. Ero on irrotustyö W. Kolme pystysuoraa fotoninuolta alkaa alemmalta viivalta. Nuolen pituus on fotonin energia hf. Punaisen valon fotoni, 650 nanometriä ja 1,91 elektronivolttia, jää ylemmän viivan alle. Silloin hf on pienempi kuin W, eikä elektroni irtoa. Vihreän valon fotoni, 525 nanometriä, ulottuu juuri ylemmälle viivalle. Silloin hf on yhtä suuri kuin W. Violetin valon fotoni, 405 nanometriä ja 3,06 elektronivolttia, ulottuu viivan yli. Ylimenevä osa, 0,70 elektronivolttia, on elektronin suurin liike-energia E k max. Se on merkitty sinisellä hakasella." style="max-width:100%;font-size:24px">
  <image href="pics/fy8/fy8-1-energia.webp" x="0" y="2.5" width="600" height="316.2" preserveAspectRatio="none"/>
  <foreignObject x="92" y="66" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{irti}$</div></foreignObject>
  <foreignObject x="11" y="207.5" width="133" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{metallissa}$</div></foreignObject>
  <foreignObject x="532" y="136.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$W$</div></foreignObject>
  <foreignObject x="214" y="150.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#db0000">$hf$</div></foreignObject>
  <foreignObject x="158.5" y="233.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$650\,\text{nm}$</div></foreignObject>
  <foreignObject x="171" y="263.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$hf < W$</div></foreignObject>
  <foreignObject x="334" y="136.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#3fc600">$hf$</div></foreignObject>
  <foreignObject x="278.5" y="233.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$525\,\text{nm}$</div></foreignObject>
  <foreignObject x="291" y="263.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$hf = W$</div></foreignObject>
  <foreignObject x="454" y="95.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6f00ac">$hf$</div></foreignObject>
  <foreignObject x="398.5" y="233.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$405\,\text{nm}$</div></foreignObject>
  <foreignObject x="411" y="263.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$hf > W$</div></foreignObject>
  <foreignObject x="153" y="191.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#1971c2">$e^-$</div></foreignObject>
  <foreignObject x="478" y="39" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2">$E_\text{k,max}$</div></foreignObject>
</svg>

```pysahdy
Ajattele aaltomallia. Elektroni voi kerätä energiaa vain pinta-alalta $1{,}0 \cdot 10^{-19}\,\text{m}^2$. Se on suunnilleen yhden atomin ala. Himmeän valon intensiteetti on $1{,}0 \cdot 10^{-3}\,\text{W/m}^2$. Sinkin irrotustyö on $4{,}3\,\text{eV}$. Kauanko energian keräämiseen menisi? Entä mitä kokeessa nähdään?
---
Elektronin saama teho on $P = 1{,}0 \cdot 10^{-3}\,\text{W/m}^2 \cdot 1{,}0 \cdot 10^{-19}\,\text{m}^2 = 1{,}0 \cdot 10^{-22}\,\text{W}$. Irrotustyö on $W = 4{,}3 \cdot 1{,}602 \cdot 10^{-19}\,\text{J} = 6{,}9 \cdot 10^{-19}\,\text{J}$. Aika on $t = W/P = 6{,}9 \cdot 10^{3}\,\text{s}$, eli noin $1{,}9\,\text{h}$. Kokeessa elektroneja irtoaa silti heti, joten aaltomalli ei kelpaa.
```

Tällä mallilla jokainen havainto selittyy. Samanvärisellä valolla intensiteetti kertoo, kuinka monta fotonia osuu pintaan sekunnissa. Kirkkaampi valo irrottaa siksi sekunnissa enemmän elektroneja. Yksittäinen elektroni saa silti vain yhden fotonin energian. Taajuus määrää yhden fotonin energian ja siksi elektronin suurimman liike-energian. Viivettä ei ole, koska jo ensimmäinen riittävän energinen fotoni voi irrottaa elektronin. Tässä mallissa energia on **kvantittunut**. Se tarkoittaa, että säteily ja aine vaihtavat energiaa vain kokonaisina fotonin energioina.

```pysahdy
Punaisen valon yhden fotonin energia on pienempi kuin metallin irrotustyö $W$, eikä elektroneja irtoa. Mitä nähdään, jos valon taajuutta kasvatetaan niin, että fotonin energia on vain vähän suurempi kuin $W$? Valo pysyy himmeänä.
---
Elektroneja alkaa irrota heti, koska yksi fotoni riittää. Liike-energia $hf - W$ on melkein nolla. Elektroneja irtoaa vähän, koska himmeä valo tuo vähän fotoneja sekunnissa.
```

<figure class="unit-photo"><img src="pics/fy8/photomultiplier-tube.webp" alt="Suuri pyöreä lasikupu museon vitriinissä. Kuvun sisäpinta on kuin peili."><figcaption>Valomonistinputki museossa Tokiossa. Se on Super-Kamiokanden neutrinoilmaisimesta. Fotoni osuu kuvun sisäpintaan ja irrottaa elektronin. Tämä on valosähköinen ilmiö. Putki vahvistaa elektronin mitattavaksi sähköpulssiksi.</figcaption></figure>

### Elektronivoltti
Fotonin ja elektronin energiat ovat jouleina hyvin pieniä lukuja. Siksi niille käytetään usein yksikköä **elektronivoltti** ($\text{eV}$). Yksi elektronivoltti on se energia, jonka elektroni saa, kun se kiihtyy sähkökentässä $1\,\text{V}$:n jännitteen läpi. Elektronin varauksen suuruus on $e = 1{,}602 \cdot 10^{-19}\,\text{C}$. Siksi $$
\begin{aligned}
&1\,\text{eV} \\
&= 1{,}602 \cdot 10^{-19}\,\text{C} \cdot 1\,\text{V} \\
&= 1{,}602 \cdot 10^{-19}\,\text{J}
\end{aligned}
$$. Muunnos tehdään sijoittamalla. Esimerkiksi $$
\begin{aligned}
&3{,}20 \cdot 10^{-19}\,\text{J} \\
&= \tfrac{3{,}20 \cdot 10^{-19}}{1{,}602 \cdot 10^{-19}}\,\text{eV} \\
&\approx 2{,}00\,\text{eV}
\end{aligned}
$$.

## Kaava: Fotonin energia

### Taajuus ja aallonpituus
Säteilyn taajuus on $f$. Tämän säteilyn fotonin energia on
```kaavat
fotonin energia :: E = hf
```
Tässä $E$ on fotonin energia ($\text{J}$), $h = 6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s}$ on Planckin vakio ja $f$ on säteilyn taajuus ($\text{Hz}$). Sähkömagneettinen säteily etenee tyhjiössä valon nopeudella $c = 2{,}998 \cdot 10^8\,\text{m/s}$. Aaltoliikkeen perusyhtälö on $c = f\lambda$. Sijoitetaan siihen $f = \tfrac{c}{\lambda}$, ja saadaan
```kaavat
fotonin energia :: E = \frac{hc}{\lambda}
```
Tässä $\lambda$ on säteilyn aallonpituus tyhjiössä ($\text{m}$). Mitä lyhyempi aallonpituus on, sitä suurempi on fotonin energia. Esimerkki: vihreän valon aallonpituus on $\lambda = 500\,\text{nm}$. Sen fotonin energia on $$
\begin{aligned}
&E \\
&= \tfrac{6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s} \cdot 2{,}998 \cdot 10^8\,\text{m/s}}{500 \cdot 10^{-9}\,\text{m}} \\
&= 3{,}97 \cdot 10^{-19}\,\text{J}
\end{aligned}
$$ eli $2{,}48\,\text{eV}$. Arvioita varten kannattaa muuntaa tulo $hc$ kerran elektronivolteiksi ja nanometreiksi. Muunnoksessa käytetään yhtälöitä $1\,\text{eV} = 1{,}602 \cdot 10^{-19}\,\text{J}$ ja $1\,\text{m} = 10^{9}\,\text{nm}$. Tulo on

```latex
\begin{aligned}
hc &= 1{,}986 \cdot 10^{-25}\,\text{J}\,\text{m} \\
&= \tfrac{1{,}986 \cdot 10^{-25}}{1{,}602 \cdot 10^{-19}}\,\text{eV}\,\text{m} \\
&\approx 1{,}240 \cdot 10^{-6}\,\text{eV}\,\text{m} \\
&= 1240\,\text{eV}\,\text{nm}
\end{aligned}
```
Sen avulla saa nopean arvion. Fotonin, jonka aallonpituus on $500\,\text{nm}$, energia on noin $1240\,\text{eV}\,\text{nm} : 500\,\text{nm} \approx 2{,}5\,\text{eV}$.

### Valosähköinen yhtälö
Kun fotoni irrottaa elektronin, osa fotonin energiasta kuluu irrotustyöhön. Loppu jää elektronin liike-energiaksi. Energian säilymisestä saadaan Einsteinin valosähköinen yhtälö
```latex
hf = W + E_\text{k,max}
```
Tässä $hf$ on fotonin energia, $W$ on metallin irrotustyö ja $E_\text{k,max}$ on irtoavan elektronin suurin mahdollinen liike-energia. Liike-energia on *suurin*, koska syvemmältä metallista irtoava elektroni menettää osan energiastaan jo matkalla pintaan. Sen liike-energia jää pienemmäksi. Elektroneja irtoaa vain, jos $hf \geq W$. Pienin irrottava taajuus on **rajataajuus** $f_0 = \tfrac{W}{h}$. Sitä vastaa pisin irrottava aallonpituus $\lambda_0 = \tfrac{hc}{W}$. Natriumilla $\lambda_0 \approx 525\,\text{nm}$. Se on vihreän valon keskivaiheilla. Punainen, keltainen ja kellertävän vihreä valo eivät siis irrota natriumista elektroneja. Sinivihreä, sininen ja violetti valo irrottavat.

<svg data-fig="kuvaaja" viewBox="0 0 600 400" role="img" aria-label="Kuvaaja mittakaavassa. Se näyttää irtoavien elektronien suurimman liike-energian elektronivoltteina, kun valon taajuus muuttuu. Taajuusakseli alkaa nollasta ja päättyy 16 kertaa 10 potenssiin 14 hertsiin. Natriumin suora alkaa vaaka-akselilta rajataajuudelta 5,7 kertaa 10 potenssiin 14 hertsiä. Se nousee arvoon 4,3 elektronivolttia. Sinkin suora alkaa rajataajuudelta 10,5 kertaa 10 potenssiin 14 hertsiä. Se on natriumin suoran suuntainen. Rajataajuuden alapuolella elektroneja ei irtoa. Natriumin suoralle on piirretty katkoviivoin kolmio, joka näyttää kulmakertoimen. Merkintä kertoo, että kulmakerroin on Planckin vakio h." style="max-width:100%;font-size:24px">
  <line x1="136.5" y1="340" x2="136.5" y2="56" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="177" y1="340" x2="177" y2="56" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="217.5" y1="340" x2="217.5" y2="56" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="258" y1="340" x2="258" y2="56" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="298.5" y1="340" x2="298.5" y2="56" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="339" y1="340" x2="339" y2="56" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="379.5" y1="340" x2="379.5" y2="56" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="420" y1="340" x2="420" y2="56" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="283" x2="420" y2="283" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="226.5" x2="420" y2="226.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="169.5" x2="420" y2="169.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="113" x2="420" y2="113" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="56" x2="420" y2="56" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="95" y1="340" x2="434" y2="340" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M446,340 L433,346 L433,334 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="96" y1="341" x2="96" y2="42" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M96,30 L102,43 L90,43 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="136.5" y1="340" x2="136.5" y2="347" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="126.5" y="349.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2$</div></foreignObject>
  <line x1="177" y1="340" x2="177" y2="347" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="167" y="349.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$4$</div></foreignObject>
  <line x1="217.5" y1="340" x2="217.5" y2="347" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="207.5" y="349.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$6$</div></foreignObject>
  <line x1="258" y1="340" x2="258" y2="347" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="248" y="349.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$8$</div></foreignObject>
  <line x1="298.5" y1="340" x2="298.5" y2="347" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="282" y="349.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$10$</div></foreignObject>
  <line x1="339" y1="340" x2="339" y2="347" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="322.5" y="349.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$12$</div></foreignObject>
  <line x1="379.5" y1="340" x2="379.5" y2="347" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="363" y="349.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$14$</div></foreignObject>
  <line x1="420" y1="340" x2="420" y2="347" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="403.5" y="349.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$16$</div></foreignObject>
  <line x1="89" y1="283" x2="96" y2="283" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="64" y="268.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$1$</div></foreignObject>
  <line x1="89" y1="226.5" x2="96" y2="226.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="64" y="212" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$2$</div></foreignObject>
  <line x1="89" y1="169.5" x2="96" y2="169.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="64" y="155" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$3$</div></foreignObject>
  <line x1="89" y1="113" x2="96" y2="113" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="64" y="98.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$4$</div></foreignObject>
  <line x1="89" y1="56" x2="96" y2="56" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="64" y="41.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$5$</div></foreignObject>
  <foreignObject x="66" y="345.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$0$</div></foreignObject>
  <foreignObject x="452" y="325.5" width="137" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$f\ (10^{14}\,\text{Hz})$</div></foreignObject>
  <foreignObject x="86" y="-0.5" width="137" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$E_\text{k,max}\ (\text{eV})$</div></foreignObject>
  <polyline points="211.5,340 420,98" fill="none" stroke="#e8590c" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <circle cx="211.5" cy="340" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <foreignObject x="430" y="83.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#e8590c">$\text{natrium}$</div></foreignObject>
  <foreignObject x="170.5" y="305.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#e8590c">$f_0$</div></foreignObject>
  <polyline points="308.5,340 420,210.5" fill="none" stroke="#6c757d" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <circle cx="308.5" cy="340" r="6.5" fill="#6c757d" stroke="#ffffff" stroke-width="2"/>
  <foreignObject x="430" y="196" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6c757d">$\text{sinkki}$</div></foreignObject>
  <foreignObject x="267.5" y="305.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6c757d">$f_0$</div></foreignObject>
  <line x1="278" y1="262.5" x2="359" y2="262.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="359" y1="262.5" x2="359" y2="168.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <foreignObject x="120.5" y="115.5" width="183" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$\text{kulmakerroin} = h$</span></div></foreignObject>
</svg>

Yhtälö voidaan kirjoittaa muotoon $E_\text{k,max} = hf - W$. Tämä on suoran yhtälö. Suurin liike-energia kasvaa tasaisesti taajuuden mukana. Suoran kulmakerroin on Planckin vakio $h$ kaikille metalleille. Eri metallien suorat ovat siksi yhdensuuntaiset. Ne alkavat vaaka-akselilta kunkin metallin rajataajuudelta. Robert Millikan mittasi tällaisia suoria vuonna 1916. Hän sai suorien kulmakertoimesta Planckin vakion. Valon intensiteetti ei esiinny yhtälössä lainkaan.

### Liike-energian mittaaminen: pysäytysjännite
Elektronien suurin liike-energia mitataan valokennolla. Valo irrottaa elektroneja kennon metallilevystä. Tämä levy on katodi. Elektronit lentävät vastapäiselle levylle eli anodille, ja piirissä kulkee virta. Levyjen välille voidaan kytkeä jännite, joka hidastaa elektroneja. Silloin yhä harvempi elektroni pääsee anodille. **Pysäytysjännite** $U_\text{s}$ on pienin hidastava jännite, jolla virta lakkaa kokonaan. Silloin sähkökentän tekemä työ $eU_\text{s}$ riittää juuri pysäyttämään nopeimmatkin elektronit:
```latex
eU_\text{s} = E_\text{k,max} = hf - W
```
Kaavassa $e$ on alkeisvaraus ja $U_\text{s}$ on pysäytysjännite ($\text{V}$). Pysäytysjännite voltteina on sama luku kuin suurin liike-energia elektronivoltteina. Jos $E_\text{k,max} = 0{,}78\,\text{eV}$, niin $U_\text{s} = 0{,}78\,\text{V}$. Kuvaajassa $(f, U_\text{s})$ pisteet ovat suoralla. Suoran kulmakerroin on $\tfrac{h}{e}$, ja suora leikkaa taajuusakselin rajataajuudella $f_0$. Kun valoa kirkastetaan, virta kasvaa mutta pysäytysjännite ei muutu.

Kuvassa on valokennon kytkentä. Kuvassa on myös periaatekuvaaja virrasta jännitteen funktiona. Valon taajuus on sama, ja valotehoja on kaksi.

<svg data-fig="pysaytys" viewBox="0 0 600 776" role="img" aria-label="Ylhäällä on valokenno. Valo irrottaa katodista elektroneja, ja ne lentävät anodille. Ulkoisessa piirissä on virtamittari ja säädettävä jännitelähde. Lähteen plusnapa on katodin puolella ja miinusnapa anodin puolella, joten jännite hidastaa elektroneja. Alhaalla on periaatekuvaaja virrasta I jännitteen U funktiona. Valon taajuus on sama, ja valotehoja on kaksi. Kirkkaammalla valolla virta on kaksinkertainen. Silti kumpikin käyrä päättyy nollaan samassa kohdassa U = −U_s eli pysäytysjännitteellä. Kiihdyttävällä puolella lähteen navat on vaihdettu." style="max-width:100%;font-size:24px">
  <ellipse cx="300" cy="140" rx="190" ry="78" fill="#eef5f9" stroke="#6c757d" stroke-width="3"/>
  <rect x="160" y="92" width="16" height="96" rx="4" fill="#c4ccd4" stroke="#1f2933" stroke-width="2.5"/>
  <rect x="424" y="92" width="16" height="96" rx="4" fill="#c4ccd4" stroke="#1f2933" stroke-width="2.5"/>
  <polyline points="284,22 282,21.5 280,21 278.5,20.5 277,21 276,21.5 276,22.5 276,24 276.5,26 277,28 278,30 278.5,32 279,34 279,35.5 278.5,36 277.5,36.5 276,36.5 274.5,36.5 272.5,36 270,35 268,34.5 266,34 264.5,34 263.5,34 263,35 263,36.5 263,38 263.5,40 264.5,42 265,44 265.5,46 266,47.5 266,49 265,49.5 264,50 262.5,50 260.5,49.5 258.5,49 256.5,48 254.5,47.5 252.5,47 251,47.5 250.5,48 250,49 250,50 250.5,52 251,54 251.5,56 252.5,58 253,60 253,61.5 252.5,62.5 251.5,63 250.5,63.5 249,63 247,62.5 244.5,62 242.5,61 240.5,60.5 239,60.5 238,60.5 237,61.5 237,62.5 237,64 237.5,66 238,68 239,70 239.5,72 240,74 240,75.5 239.5,76 238.5,76.5 237,76.5 235,76 233,75.5 231,75 229,74.5 227,74 225.5,74 224.5,74 224,75 223.5,76.5 224,78 224.5,80 225.5,82 226,84 226.5,86 227,87.5 226.5,89 226,89.5 225,90 223,90 221.5,89.5 219,88.5 217,88 215,87.5 213.5,87 212,87 211,88 210.5,89 210.5,90 211,92 212,94 212.5,96 213,98 213.5,100 213.5,101.5 213.5,102.5 212.5,103 211,103.5 209.5,103 207.5,102.5 205.5,101.5 203.5,101 201.5,100.5 199.5,100.5 198.5,100.5 198,101.5 197.5,102.5 198,104 198.5,106 199,108 199.5,110 200.5,112 200.5,114 200.5,115.5 200,116 199,116.5 197.5,116.5 195.5,116 193.5,115.5 192.5,115" fill="none" stroke="#e8590c" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <path d="M179.5,128.5 L188.5,107 L201,119 Z" fill="#e8590c" stroke-linejoin="round"/>
  <circle cx="230" cy="120" r="13" fill="#d0e6fb" stroke="#1971c2" stroke-width="3"/>
  <line x1="224" y1="120" x2="236" y2="120" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="246" y1="120" x2="283" y2="120" stroke="#1971c2" stroke-width="3" stroke-linecap="butt"/>
  <path d="M294,120 L282,125.5 L282,114.5 Z" fill="#1971c2" stroke-linejoin="round"/>
  <circle cx="290" cy="160" r="13" fill="#d0e6fb" stroke="#1971c2" stroke-width="3"/>
  <line x1="284" y1="160" x2="296" y2="160" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="306" y1="160" x2="343" y2="160" stroke="#1971c2" stroke-width="3" stroke-linecap="butt"/>
  <path d="M354,160 L342,165.5 L342,154.5 Z" fill="#1971c2" stroke-linejoin="round"/>
  <foreignObject x="290" y="11.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#e8590c">$\text{valo}$</div></foreignObject>
  <line x1="102" y1="140" x2="156" y2="140" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="444" y1="140" x2="498" y2="140" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="13" y="125.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{katodi}$</div></foreignObject>
  <foreignObject x="504" y="125.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{anodi}$</div></foreignObject>
  <foreignObject x="353.5" y="103.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#1971c2">$e^-$</div></foreignObject>
  <polyline points="168,188 168,290 196,290" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <circle cx="220" cy="290" r="24" fill="#ffffff" stroke="#1f2933" stroke-width="3"/>
  <foreignObject x="210" y="275.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{A}$</div></foreignObject>
  <polyline points="244,290 330,290" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <line x1="330" y1="260" x2="330" y2="320" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="350" y1="275" x2="350" y2="305" stroke="#1f2933" stroke-width="8" stroke-linecap="butt"/>
  <polyline points="350,290 432,290 432,188" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <line x1="308" y1="324" x2="369" y2="263" stroke="#7048e8" stroke-width="3" stroke-linecap="butt"/>
  <path d="M378,254 L372.5,268.5 L363.5,259.5 Z" fill="#7048e8" stroke-linejoin="round"/>
  <foreignObject x="298" y="241.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$+$</div></foreignObject>
  <foreignObject x="366" y="301.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$-$</div></foreignObject>
  <foreignObject x="222" y="331.5" width="236" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{säädettävä jännite}\ U$</div></foreignObject>
  <foreignObject x="109" y="331.5" width="87" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{virta}\ I$</div></foreignObject>
  <line x1="12" y1="372" x2="588" y2="372" stroke="#c9c2b2" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 6"/>
  <line x1="40" y1="720" x2="548" y2="720" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M560,720 L547,726 L547,714 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="300" y1="721" x2="300" y2="404" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M300,392 L306,405 L294,405 Z" fill="#1f2933" stroke-linejoin="round"/>
  <foreignObject x="568" y="705.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$U$</div></foreignObject>
  <foreignObject x="314" y="383.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$I$</div></foreignObject>
  <polyline points="180,720 182.5,714.5 185,709 187,703.5 189.5,698 192,692.5 194.5,687.5 197,682 199,677 201.5,672 204,667 206.5,662 209,657 211,652 213.5,647 216,642.5 218.5,637.5 221,633 223,628.5 225.5,623.5 228,619 230.5,614.5 233,610.5 235,606 237.5,601.5 240,597.5 242.5,593.5 245,589 247,585 249.5,581 252,577 254.5,573.5 257,569.5 259,565.5 261.5,562 264,558.5 266.5,554.5 269,551 271,547.5 273.5,544 276,541 278.5,537.5 281,534 283,531 285.5,528 288,524.5 290.5,521.5 293,518.5 295,515.5 297.5,513 300,510 302.5,507 305,504.5 307,502 309.5,499 312,496.5 314.5,494 317,492 319,489.5 321.5,487 324,485 326.5,482.5 329,480.5 331,478.5 333.5,476.5 336,474.5 338.5,472.5 341,470.5 343,468.5 345.5,467 348,465 350.5,463.5 353,462 355,460.5 357.5,459 360,457.5 362.5,456 365,455 367,453.5 369.5,452.5 372,451 374.5,450 377,449 379,448 381.5,447 384,446.5 386.5,445.5 389,444.5 391,444 393.5,443.5 396,443 398.5,442.5 401,442 403,441.5 405.5,441 408,440.5 410.5,440.5 413,440.5 415,440 417.5,440 420,440 422.5,440 425,440 427,440 429.5,440 432,440 434.5,440 437,440 439,440 441.5,440 444,440 446.5,440 449,440 451,440 453.5,440 456,440 458.5,440 461,440 463,440 465.5,440 468,440 470.5,440 473,440 475,440 477.5,440 480,440 482.5,440 485,440 487,440 489.5,440 492,440 494.5,440 497,440 499,440 501.5,440 504,440 506.5,440 509,440 511,440 513.5,440 516,440 518.5,440 521,440 523,440 525.5,440 528,440 530.5,440 533,440 535,440 537.5,440 540,440" fill="none" stroke="#e8590c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>
  <polyline points="180,720 182.5,717 185,714.5 187,711.5 189.5,709 192,706.5 194.5,703.5 197,701 199,698.5 201.5,696 204,693.5 206.5,691 209,688.5 211,686 213.5,683.5 216,681 218.5,679 221,676.5 223,674 225.5,672 228,669.5 230.5,667.5 233,665 235,663 237.5,661 240,659 242.5,656.5 245,654.5 247,652.5 249.5,650.5 252,648.5 254.5,646.5 257,644.5 259,643 261.5,641 264,639 266.5,637.5 269,635.5 271,634 273.5,632 276,630.5 278.5,628.5 281,627 283,625.5 285.5,624 288,622.5 290.5,621 293,619.5 295,618 297.5,616.5 300,615 302.5,613.5 305,612.5 307,611 309.5,609.5 312,608.5 314.5,607 317,606 319,604.5 321.5,603.5 324,602.5 326.5,601.5 329,600 331,599 333.5,598 336,597 338.5,596 341,595 343,594.5 345.5,593.5 348,592.5 350.5,592 353,591 355,590 357.5,589.5 360,589 362.5,588 365,587.5 367,587 369.5,586 372,585.5 374.5,585 377,584.5 379,584 381.5,583.5 384,583 386.5,582.5 389,582.5 391,582 393.5,581.5 396,581.5 398.5,581 401,581 403,580.5 405.5,580.5 408,580.5 410.5,580 413,580 415,580 417.5,580 420,580 422.5,580 425,580 427,580 429.5,580 432,580 434.5,580 437,580 439,580 441.5,580 444,580 446.5,580 449,580 451,580 453.5,580 456,580 458.5,580 461,580 463,580 465.5,580 468,580 470.5,580 473,580 475,580 477.5,580 480,580 482.5,580 485,580 487,580 489.5,580 492,580 494.5,580 497,580 499,580 501.5,580 504,580 506.5,580 509,580 511,580 513.5,580 516,580 518.5,580 521,580 523,580 525.5,580 528,580 530.5,580 533,580 535,580 537.5,580 540,580" fill="none" stroke="#e8590c" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/>
  <circle cx="180" cy="720" r="7" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <line x1="180" y1="720" x2="180" y2="732" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <foreignObject x="157.5" y="737.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$-U_\text{s}$</div></foreignObject>
  <foreignObject x="312" y="731.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$0$</div></foreignObject>
  <foreignObject x="395" y="401.5" width="133" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{kirkas valo}$</div></foreignObject>
  <foreignObject x="395" y="541.5" width="133" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{himmeä valo}$</div></foreignObject>
  <foreignObject x="30" y="737.5" width="120" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$\text{hidastava}$</div></foreignObject>
  <foreignObject x="415" y="737.5" width="145" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6b7480">$\text{kiihdyttävä}$</div></foreignObject>
  <foreignObject x="40" y="625.5" width="99" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{sama}\ -U_\text{s}$</div></foreignObject>
  <line x1="100" y1="658" x2="174" y2="712" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
</svg>

```pysahdy
Natriumin irrotustyö on $2{,}4\,\text{eV}$. Fotonin energia kasvaa $3{,}0\,\text{eV}$:sta $6{,}0\,\text{eV}$:iin. Kaksinkertaistuuko elektronien suurin liike-energia?
---
Ei. Yhtälöstä $E_\text{k,max} = hf - W$ saadaan ensin $3{,}0\,\text{eV} - 2{,}4\,\text{eV} = 0{,}6\,\text{eV}$ ja sitten $6{,}0\,\text{eV} - 2{,}4\,\text{eV} = 3{,}6\,\text{eV}$. Irrotustyö vähennetään aina, joten liike-energia kasvaa yli viisinkertaiseksi.
```

### Sinkki tarvitsee lyhytaaltoista ultraviolettia
Rajataajuutta vastaa **raja-aallonpituus** $\lambda_0 = hc : W$. Sitä pidempiaaltoinen säteily ei irrota elektroneja. Sinkistä irtoaa elektroneja vain, jos fotonin energia on suurempi kuin sinkin irrotustyö. Irrotustyö on $4{,}34\,\text{eV}$, joten raja-aallonpituus on $$
\begin{aligned}
\lambda_0 &\approx 1240\,\text{eV}\,\text{nm} : 4{,}34\,\text{eV} \\
&\approx 286\,\text{nm}
\end{aligned}
$$. Tavallinen $365\,\text{nm}$:n UV-A-lamppu ei siksi riitä. Lyhytaaltoisempi säteily, esimerkiksi $254\,\text{nm}$:n UV-C, voi irrottaa elektroneja. Koe onnistuu parhaiten, kun sinkkipinta on juuri hiottu. Pinnan oksidikerros ja lika heikentävät ilmiötä.

UV-C-säteily vaurioittaa silmiä ja ihoa jo lyhyessä ajassa. Koulussa koetta ei tehdä suojaamattomalla UV-C-lampulla. Opettaja voi näyttää kokeen suojatulla laitteistolla. Muuten ilmiötä tutkitaan simulaatiolla ja valmiilla mittausaineistolla.

## Esimerkki
Violetti laserosoitin lähettää valoa, jonka aallonpituus on $405\,\text{nm}$. Valo osuu natriumpintaan, jonka irrotustyö on $2{,}36\,\text{eV}$. Kuinka suuri on irtoavien elektronien suurin liike-energia elektronivoltteina?

<!-- vaihe -->

**Tunnetut ja kysytty.** Aallonpituus on $\lambda = 405\,\text{nm}$ ja irrotustyö on $W = 2{,}36\,\text{eV}$. Lisäksi tunnetaan Planckin vakio $h = 6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s}$, valon nopeus $c = 2{,}998 \cdot 10^8\,\text{m/s}$ ja yhtälö $1\,\text{eV} = 1{,}602 \cdot 10^{-19}\,\text{J}$.

Kysytään suurinta liike-energiaa $E_\text{k,max}$.

<!-- vaihe -->

**Periaate.** Yksi fotoni luovuttaa koko energiansa yhdelle elektronille. Energia säilyy. Fotonin energiasta kuluu irrotustyö $W$ elektronin irrottamiseen, ja loppu jää liike-energiaksi. Valosähköinen yhtälö pätee, jos fotonin energia riittää irrotukseen. Tämä tarkistetaan tuloksesta.

<!-- vaihe -->

**Kaava ratkaistuna.** Valosähköisestä yhtälöstä ratkaistaan $E_\text{k,max}$. Fotonin energia kirjoitetaan aallonpituuden avulla:
```latex
E_\text{k,max} = \frac{hc}{\lambda} - W
```

<!-- vaihe -->

**Yksikkömuunnokset.** Aallonpituus muunnetaan metreiksi: $\lambda = 405\,\text{nm} = 405 \cdot 10^{-9}\,\text{m}$. Irrotustyö muunnetaan jouleiksi sijoittamalla $1\,\text{eV} = 1{,}602 \cdot 10^{-19}\,\text{J}$: $W = 2{,}36\,\text{eV} = 2{,}36 \cdot 1{,}602 \cdot 10^{-19}\,\text{J} = 3{,}781 \cdot 10^{-19}\,\text{J}$.

<!-- vaihe -->

**Sijoitus.**
```latex
\begin{aligned}
&E_\text{k,max} = \frac{hc}{\lambda} - W \\
&= \frac{6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s} \cdot 2{,}998 \cdot 10^8\,\tfrac{\text{m}}{\text{s}}}{405 \cdot 10^{-9}\,\text{m}} \\
&\quad - 3{,}781 \cdot 10^{-19}\,\text{J} \\
&= 4{,}905 \cdot 10^{-19}\,\text{J} - 3{,}781 \cdot 10^{-19}\,\text{J} \\
&= 1{,}124 \cdot 10^{-19}\,\text{J} \\
&= \frac{1{,}124 \cdot 10^{-19}}{1{,}602 \cdot 10^{-19}}\,\text{eV} \\
&= 0{,}702\,\text{eV}
\end{aligned}
```

<!-- vaihe -->

**Tulos.** Irtoavien elektronien suurin liike-energia on $0{,}70\,\text{eV}$. Tulos ilmoitetaan kahdella desimaalilla. Syy on tämä: tulos on kahden lähes yhtä suuren energian erotus, ja irrotustyö $2{,}36\,\text{eV}$ on annettu sadasosan tarkkuudella.

<!-- vaihe -->

**Järkevyys.** Fotonin energia on $3{,}06\,\text{eV}$. Se on suurempi kuin irrotustyö $2{,}36\,\text{eV}$, joten elektroneja todella irtoaa. Liike-energia on positiivinen ja pienempi kuin fotonin energia, kuten pitääkin. Arvio pyöreillä luvuilla: $E \approx 1240\,\text{eV}\,\text{nm} : 405\,\text{nm} \approx 3{,}1\,\text{eV}$ ja $3{,}1\,\text{eV} - 2{,}4\,\text{eV} = 0{,}7\,\text{eV}$.

## Yleinen virhekäsitys
Moni ajattelee, että kirkkaampi valo antaa elektroneille enemmän energiaa, koska kirkas valo tuo pinnalle enemmän energiaa. Kirkkaampi valo tuo kuitenkin enemmän *fotoneja*. Fotonit eivät ole yksittäin energisempiä. Yksi elektroni saa aina yhden fotonin energian. Siksi saman värisen valon kirkastaminen kasvattaa sekunnissa irtoavien elektronien määrää, mutta ei niiden suurinta liike-energiaa. Tämän takia kirkaskaan punainen valo ei irrota sinkistä elektroneja. Jokaisen punaisen fotonin energia jää pienemmäksi kuin irrotustyö.

Toinen virhe on ajatella, että fotoni on pieni valon ”pallo”, jolla on tietty paikka ja koko. Sen mukaan valo olisi joko aalto tai hiukkasjoukko. Valosähköisessä ilmiössä valon energian siirtyminen näkyy kvantteina. Valon interferenssi eli aaltojen yhteisvaikutus selittyy kuitenkin aaltomallilla. Valon kaksoisluonteeseen palataan luvussa *Valo ja elektroni aaltoina ja hiukkasina*.

## Tiivistelmä
- Valosähköisessä ilmiössä valo irrottaa elektroneja metallin pinnasta. Pienin energia, joka irrottamiseen tarvitaan, on metallin irrotustyö $W$. Sinkki tarvitsee ultraviolettisäteilyä, jonka aallonpituus on alle noin $286\,\text{nm}$.
- Valon energia on kvantittunut fotoneiksi. Fotonin energia on $E = hf = \tfrac{hc}{\lambda}$, ja tässä $h = 6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s}$.
- Yksi fotoni luovuttaa energiansa yhdelle elektronille: $hf = W + E_\text{k,max}$. Elektroneja irtoaa vain, kun $hf \geq W$ eli $f \geq f_0 = \tfrac{W}{h}$.
- Samanvärisellä valolla intensiteetti määrää sekunnissa irtoavien elektronien määrän. Taajuus määrää niiden suurimman liike-energian.
- $1\,\text{eV} = 1{,}602 \cdot 10^{-19}\,\text{J}$.
