# Liikeyhtälö kytketyille kappaleille

> **Miksi** pöydän reunalta riippuva punnus putoaa hitaammin kuin vapaasti pudotessaan, kun se vetää langalla pöydällä olevaa kärryä mukanaan?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Kuvitus: fysiikan luokan pöytä. Pöydällä on kärry, jonka päällä on kaksi metallipunnusta. Kärryyn sidottu lanka kulkee pöydän reunalla olevan väkipyörän yli. Langan toisessa päässä roikkuu yksi metallipunnus. Pöydällä on mitta-asteikko ja sekuntikello. Oppilas seisoo pöydän vieressä." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy4/fy4-13-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Ydinajatus
Joskus kaksi kappaletta liikkuu yhdessä, koska lanka sitoo ne toisiinsa. Kun lanka on kireä eikä veny, kappaleet kulkevat saman matkan samassa ajassa. Silloin niiden kiihtyvyydet ovat yhtä suuret, ja merkitään niitä $a$. Lanka siirtää voiman kappaleelta toiselle: se vetää kumpaakin kappaletta itseään kohti. Tässä luvussa lanka on kevyt ja venymätön, ja väkipyörä on kevyt ja kitkaton. Väkipyörä on pyörä, jonka yli lanka kulkee. Tässä väkipyörä pysyy paikallaan. Jos väkipyörä liikkuisi, kiihtyvyydet eivät olisi yhtä suuret. Pöydän kitka ja ilmanvastus jätetään huomiotta.

Kytketyt kappaleet käsitellään yksi kerrallaan. Kummallekin piirretään oma voimakuvio. Voimakuvio on kuva, jossa on vain yhteen kappaleeseen vaikuttavat voimat. Kummallekin kirjoitetaan myös oma liikeyhtälö. Kuvan kärryyn vaikuttavat paino $\overline{G}_1$, pöydän tukivoima $\overline{N}$ ja langan jännitysvoima $\overline{T}_1$. Jännitysvoima on voima, jolla kireä lanka vetää kappaletta. Riippuvaan punnukseen vaikuttavat paino $\overline{G}_2$ ja langan jännitysvoima $\overline{T}_2$.

<svg data-fig="tilanne" viewBox="0 0 600 340" role="img" aria-label="Kaksi kappaletta ja niiden voimakuviot. Vasemmalla on tilannekuva: pöydällä on kärry, ja siihen sidottu lanka kulkee pöydän reunan väkipyörän yli riippuvaan punnukseen. Kärryn yllä on kaksi ohutta nuolta: sininen nopeus oikealle ja lyhyempi oranssi kiihtyvyys oikealle. Oikealla ylhäällä on kärryn voimakuvio. Kärry on suorakulmio. Paino G1 lähtee keskipisteestä alas. Pöydän tukivoima N lähtee alapinnasta ylös, ja se on yhtä pitkä kuin paino. Langan jännitysvoima T1 lähtee oikeasta reunasta oikealle. Oikealla alhaalla on riippuvan punnuksen voimakuvio: paino G2 lähtee keskipisteestä alas ja langan jännitysvoima T2 yläpinnasta ylös. Nuoli T2 on lyhyempi kuin G2. Nuolet T1 ja T2 ovat yhtä pitkät." style="max-width:100%;font-size:24px">
  <image href="pics/fy4/fy4-13-tilanne.webp" x="1.2" y="0" width="597" height="345.8" preserveAspectRatio="none"/>
  <foreignObject x="77.5" y="7.5" width="145" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{tilannekuva}$</div></foreignObject>
  <foreignObject x="147.5" y="105.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <foreignObject x="127.5" y="65.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#e8590c">$\overline{a}$</div></foreignObject>
  <foreignObject x="35.5" y="135.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$m_1$</div></foreignObject>
  <foreignObject x="210.8" y="234.8" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$m_2$</div></foreignObject>
  <foreignObject x="312" y="7.5" width="208" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$\text{voimakuvio: kärry}$</div></foreignObject>
  <foreignObject x="312" y="187.5" width="220" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$\text{voimakuvio: punnus}$</div></foreignObject>
  <foreignObject x="439.5" y="148.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{G}_{1}$</div></foreignObject>
  <foreignObject x="379.5" y="56.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{N}$</div></foreignObject>
  <foreignObject x="499" y="89.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{T}_{1}$</div></foreignObject>
  <foreignObject x="439.5" y="293" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{G}_{2}$</div></foreignObject>
  <foreignObject x="439.5" y="234" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{T}_{2}$</div></foreignObject>
</svg>

Lanka vetää kärryä voimalla $\overline{T}_1$ ja punnusta voimalla $\overline{T}_2$. Voimat vaikuttavat eri kappaleisiin, joten ne ovat eri voimakuvioissa. Kevyt lanka ja kitkaton väkipyörä vain siirtävät voiman ja kääntävät sen suunnan. Siksi voimien suuruudet ovat samat: $T_1 = T_2 = T$. Voimat $\overline{T}_1$ ja $\overline{T}_2$ eivät kuitenkaan ole voima ja vastavoima. Kun lanka vetää kärryä, kärry vetää lankaa takaisin yhtä suurella voimalla. Tämä voima vaikuttaa lankaan, joten se ei ole kärryn voimakuviossa.

```pysahdy
Lanka vetää kärryä voimalla $\overline{T}_1$ ja punnusta voimalla $\overline{T}_2$. Miksi nämä kaksi voimaa eivät ole voima ja vastavoima?
---
Ne kuuluvat kahteen eri vuorovaikutukseen: langan ja kärryn sekä langan ja punnuksen. Voiman $\overline{T}_1$ vastavoima on voima, jolla kärry vetää lankaa.
```

<figure class="unit-photo"><img src="pics/fy4/inclined-plane-apparatus.webp" alt="Vanha koelaite: rulla kaltevalla tasolla ja riippuva punnus, joita yhdistää naru."><figcaption>Vanha kaltevan tason koelaite koulumuseossa Saksassa. Rulla ja riippuva punnus on yhdistetty narulla. Naru kulkee pyörän yli.</figcaption></figure>

Kun punnus kiihtyy alaspäin, langan jännitysvoima on pienempi kuin punnuksen paino. Kiihtyvyys on alas, joten punnuksen kokonaisvoima osoittaa alas ja $G_2 > T$. Jos $T$ olisi yhtä suuri kuin $G_2$, punnukseen vaikuttava kokonaisvoima olisi nolla. Silloin punnus ei lähtisi liikkeelle. Punnus laskee siksi hitaammin kuin vapaasti putoava kappale. Kiihtyvyys $a = \tfrac{m_2 g}{m_1 + m_2}$ on pienempi kuin $g$, koska punnuksen paino kiihdyttää myös kärryä.

```pysahdy
Kärryn massa kasvaa, mutta punnus pysyy samana. Miten punnuksen kiihtyvyys muuttuu ja miksi?
---
Kiihtyvyys pienenee. Sama paino $m_2 g$ kiihdyttää nyt suurempaa kokonaismassaa $m_1 + m_2$.
```

## Kaava: Kytkettyjen kappaleiden liikeyhtälöt
Jokaiselle kappaleelle kirjoitetaan oma liikeyhtälö $\Sigma F = ma$. Positiivinen suunta valitaan kullekin kappaleelle erikseen kiihtyvyyden suuntaan: kärryllä oikealle ja punnuksella alas. Lanka ei veny, joten kummankin kappaleen kiihtyvyys on yhtä suuri, $a$. Kärryn ja punnuksen yhtälöt ovat
```latex
\begin{aligned}
T &= m_1 a \\
m_2 g - T &= m_2 a
\end{aligned}
```
missä $m_1$ on kärryn massa (kg), $m_2$ punnuksen massa (kg), $T$ langan jännitysvoima (N), $a$ kiihtyvyys (m/s²) ja $g = 9{,}81\,\text{m/s}^2$. Tuntemattomia on kaksi, $a$ ja $T$, ja yhtälöitä on kaksi.

Lasketaan yhtälöt puolittain yhteen. Silloin $T$ poistuu, koska langan jännitysvoima on kappaleiden välinen sisäinen voima. Näin saadaan ensin kiihtyvyys ja sitten jännitysvoima:
```latex
\begin{aligned}
a &= \frac{m_2}{m_1 + m_2}\,g \\
T &= m_1 a = \frac{m_1 m_2}{m_1 + m_2}\,g
\end{aligned}
```
Jännitysvoima on aina pienempi kuin punnuksen paino $m_2 g$, koska $\tfrac{m_1}{m_1 + m_2} < 1$. Mitä raskaampi kärry on punnukseen verrattuna, sitä vähemmän kappaleet kiihtyvät. Silloin $T$ on lähempänä painoa $m_2 g$.

### Kaksi riippuvaa kappaletta
Joskus langan kummassakin päässä roikkuu kappale. Silloin raskaampi ($m_2$) laskee ja kevyempi ($m_1$) nousee. Positiivinen suunta valitaan liikkeen suuntaan: kevyemmällä ylös ja raskaammalla alas. Silloin
```latex
\begin{aligned}
T - m_1 g &= m_1 a \\
m_2 g - T &= m_2 a
\end{aligned}
```
```latex
\begin{aligned}
a &= \frac{m_2 - m_1}{m_1 + m_2}\,g \\
T &= \frac{2 m_1 m_2}{m_1 + m_2}\,g
\end{aligned}
```
missä $m_2 > m_1$. Jännitysvoima on kappaleiden painojen $m_1 g$ ja $m_2 g$ välissä. Jos massat ovat yhtä suuret, $a = 0$ ja $T = mg$.

<svg data-fig="atwood" viewBox="0 0 600 416" role="img" aria-label="Kaksi riippuvaa kappaletta ja niiden voimakuviot. Vasemmalla on tilannekuva: katosta riippuvan väkipyörän yli kulkevan langan vasemmassa päässä on kevyempi kappale ja oikeassa päässä raskaampi. Kevyemmän vieressä on oranssi nuoli ylös. Raskaamman vieressä on yhtä pitkä oranssi nuoli alas, koska kiihtyvyyksien suuruus on sama. Oikealla ylhäällä on kevyemmän kappaleen voimakuvio. Kappale on suorakulmio. Langan jännitysvoima T1 lähtee yläpinnasta ylös ja paino G1 keskipisteestä alas, ja T1 on pidempi kuin G1. Oikealla alhaalla on raskaamman kappaleen voimakuvio: T2 lähtee yläpinnasta ylös ja G2 keskipisteestä alas, ja G2 on pidempi kuin T2. Nuolet T1 ja T2 ovat yhtä pitkät." style="max-width:100%;font-size:24px">
  <image href="pics/fy4/fy4-13-atwood.webp" x="-1.3" y="-1.3" width="603" height="418.3" preserveAspectRatio="none"/>
  <foreignObject x="77.5" y="7.5" width="145" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{tilannekuva}$</div></foreignObject>
  <foreignObject x="21.5" y="173.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#e8590c">$\overline{a}$</div></foreignObject>
  <foreignObject x="217.5" y="285.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#e8590c">$\overline{a}$</div></foreignObject>
  <foreignObject x="91.5" y="255.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$m_1$</div></foreignObject>
  <foreignObject x="135.5" y="301.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$m_2$</div></foreignObject>
  <foreignObject x="305" y="7.5" width="292" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$\text{voimakuvio: kevyempi}$</div></foreignObject>
  <foreignObject x="305" y="191.5" width="292" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$\text{voimakuvio: raskaampi}$</div></foreignObject>
  <foreignObject x="439.5" y="156.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{G}_{1}$</div></foreignObject>
  <foreignObject x="439.5" y="49.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{T}_{1}$</div></foreignObject>
  <foreignObject x="545.5" y="91.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#e8590c">$\overline{a}$</div></foreignObject>
  <foreignObject x="439.5" y="382" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{G}_{2}$</div></foreignObject>
  <foreignObject x="439.5" y="228.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{T}_{2}$</div></foreignObject>
  <foreignObject x="545.5" y="319.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#e8590c">$\overline{a}$</div></foreignObject>
</svg>

### Menetelmä kytketyille kappaleille
1. **Piirrä oma voimakuvio** kummallekin kappaleelle. Lanka vetää kumpaakin kappaletta itseään kohti. Jokaisella kappaleella on oma jännitysvoiman nuoli.
2. **Valitse positiivinen suunta** kullekin kappaleelle kiihtyvyyden suuntaan. Joskus kiihtyvyyden todellista suuntaa ei tiedetä. Silloin positiivisen suunnan saa olettaa, kunhan kappaleiden suunnat sopivat yhteen langan kanssa. Jos kiihtyvyys on ratkaisussa negatiivinen, todellinen kiihtyvyys on vastakkaiseen suuntaan. Kitkan suunta riippuu liikkeen suunnasta. Siksi oletettu suunta on tarkistettava, kun tilanteessa on kitkaa.
3. **Kirjoita liikeyhtälö** $\Sigma F = ma$ kummallekin kappaleelle erikseen. Kiihtyvyys $a$ ja jännitysvoiman suuruus $T$ ovat samat molemmissa. Jos kappaletta vedetään lisäksi ulkoisella voimalla $\overline{F}$, se kuuluu vain vedettävän kappaleen voimakuvioon ja liikeyhtälöön.
4. **Ratkaise** kaksi yhtälöä. Laske ne yhteen, jolloin $T$ poistuu. Tai sijoita toisesta yhtälöstä saatu $T$ toiseen yhtälöön.
5. **Tarkista** etumerkit ja vertaa. Kun kappaleet kiihtyvät, jännitysvoima ei ole yhtä suuri kuin riippuvan kappaleen paino.

Sama menetelmä toimii, kun molemmat kappaleet ovat vaakapinnalla. Kuvassa kitka ja ilmanvastus jätetään huomiotta. Vetävä voima kuuluu vain sen kappaleen voimakuvioon, jota vedetään.

<svg data-fig="pulkat" viewBox="0 0 600 520" role="img" aria-label="Kaksi pulkkaa on jäällä, ja ne on sidottu toisiinsa narulla. Kitka ja ilmanvastus jätetään huomiotta. Ylhäällä on tilannekuva. Oikealla olevaa etupulkkaa (massa m1) vedetään oikealle voimalla F. Sen perässä tulee takapulkka (massa m2). Alhaalla on kummankin pulkan oma voimakuvio mittakaavassa. Takapulkkaan vaikuttavat paino G2, tukivoima N2 ja eteenpäin narun jännitysvoima T2. Etupulkkaan vaikuttavat paino G1, tukivoima N1, eteenpäin vetävä voima F ja taaksepäin narun jännitysvoima T1. T1 on yhtä suuri kuin T2 ja selvästi lyhyempi kuin F. Vetävä voima F on vain etupulkan kuviossa." style="max-width:100%;font-size:24px">
  <foreignObject x="14" y="7.5" width="145" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$\text{tilannekuva}$</div></foreignObject>
  <line x1="40" y1="108" x2="560" y2="108" stroke="#1f2933" stroke-width="3" stroke-linecap="round"/>
  <line x1="40" y1="108" x2="30" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="56" y1="108" x2="46" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="72" y1="108" x2="62" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="88" y1="108" x2="78" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="104" y1="108" x2="94" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="120" y1="108" x2="110" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="136" y1="108" x2="126" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="152" y1="108" x2="142" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="168" y1="108" x2="158" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="184" y1="108" x2="174" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="200" y1="108" x2="190" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="216" y1="108" x2="206" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="232" y1="108" x2="222" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="248" y1="108" x2="238" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="264" y1="108" x2="254" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="280" y1="108" x2="270" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="296" y1="108" x2="286" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="312" y1="108" x2="302" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="328" y1="108" x2="318" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="344" y1="108" x2="334" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="360" y1="108" x2="350" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="376" y1="108" x2="366" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="392" y1="108" x2="382" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="408" y1="108" x2="398" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="424" y1="108" x2="414" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="440" y1="108" x2="430" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="456" y1="108" x2="446" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="472" y1="108" x2="462" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="488" y1="108" x2="478" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="504" y1="108" x2="494" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="520" y1="108" x2="510" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="536" y1="108" x2="526" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="552" y1="108" x2="542" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <rect x="110" y="68" width="90" height="30" rx="4" fill="#d9b26a" stroke="#1f2933" stroke-width="2.5"/>
  <path d="M104,104 H204 q14,0 14,-14" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round"/>
  <foreignObject x="138.5" y="68.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$m_2$</div></foreignObject>
  <rect x="320" y="68" width="90" height="30" rx="4" fill="#d9b26a" stroke="#1f2933" stroke-width="2.5"/>
  <path d="M314,104 H414 q14,0 14,-14" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round"/>
  <foreignObject x="348.5" y="68.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$m_1$</div></foreignObject>
  <line x1="200" y1="84" x2="320" y2="84" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <line x1="410" y1="84" x2="483" y2="84" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M500,84 L482,92 L482,76 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="503.5" y="69.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <line x1="230" y1="40" x2="288" y2="40" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M300,40 L287,46 L287,34 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="301.5" y="25.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#e8590c">$\overline{a}$</div></foreignObject>
  <line x1="14" y1="134" x2="586" y2="134" stroke="#c9c2b2" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 6"/>
  <foreignObject x="14" y="143.5" width="270" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$\text{voimakuvio: takapulkka}$</div></foreignObject>
  <foreignObject x="328" y="177.5" width="258" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6b7480">$\text{voimakuvio: etupulkka}$</div></foreignObject>
  <line x1="300" y1="178" x2="300" y2="500" stroke="#c9c2b2" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 6"/>
  <rect x="90" y="312" width="90" height="56" fill="#f6f1e6" stroke="#1f2933" stroke-width="2.5"/>
  <line x1="135" y1="340" x2="135" y2="396.5" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M135,413.5 L127,395.5 L143,395.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="112.5" y="423" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{G}_{2}$</div></foreignObject>
  <line x1="107" y1="368" x2="107" y2="311.5" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M107,294.5 L115,312.5 L99,312.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="60.5" y="274" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{N}_{2}$</div></foreignObject>
  <line x1="180" y1="340" x2="193" y2="340" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M210,340 L192,348 L192,332 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="197.5" y="355.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{T}_{2}$</div></foreignObject>
  <rect x="380" y="312" width="90" height="56" fill="#f6f1e6" stroke="#1f2933" stroke-width="2.5"/>
  <line x1="425" y1="340" x2="425" y2="445.5" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M425,462.5 L417,444.5 L433,444.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="402.5" y="472" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{G}_{1}$</div></foreignObject>
  <line x1="397" y1="368" x2="397" y2="262.5" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M397,245.5 L405,263.5 L389,263.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="350.5" y="225" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{N}_{1}$</div></foreignObject>
  <line x1="470" y1="340" x2="533" y2="340" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M550,340 L532,348 L532,332 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="557.5" y="325.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <line x1="380" y1="340" x2="367" y2="340" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M350,340 L368,332 L368,348 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="323.5" y="355.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{T}_{1}$</div></foreignObject>
</svg>

## Esimerkki
Pöydällä on kärry, jonka massa on $1{,}5\,\text{kg}$. Kärryyn sidottu lanka kulkee pöydän reunalla olevan kevyen väkipyörän yli. Langan toisessa päässä roikkuu punnus, jonka massa on $0{,}60\,\text{kg}$. Kärry päästetään liikkeelle levosta. Kitka ja ilmanvastus jätetään huomiotta. Lanka on kevyt ja venymätön. Kuinka suuri on kärryn kiihtyvyys ja kuinka suuri on langan jännitysvoima?

<!-- vaihe -->

**Tunnetut ja kysytty.** $m_1 = 1{,}5\,\text{kg}$, $m_2 = 0{,}60\,\text{kg}$ ja $g = 9{,}81\,\text{m/s}^2$.

Kysytään kiihtyvyyttä $a$ ja langan jännitysvoimaa $T$.

<!-- vaihe -->

**Periaate.** Kärry ja punnus ovat kaksi kappaletta, joten kummallekin kirjoitetaan oma liikeyhtälö. Lanka ei veny, joten kappaleiden kiihtyvyydet ovat yhtä suuret, $a$. Lanka on kevyt ja väkipyörä on kevyt ja kitkaton, joten lanka vetää kumpaakin kappaletta samalla voimalla $T$. Kitkaa ei ole. Siksi vaakasuunnassa kärryyn vaikuttaa vain lanka.

<!-- vaihe -->

**Voimakuvio.** Kummallekin kappaleelle on oma voimakuvio. Kärryn positiivinen suunta on oikealle ja punnuksen alas. Pystysuunnassa kärry ei kiihdy, joten $N = G_1$. Vaakasuunnassa kärryä vetää vain $\overline{T}_1$. Punnukseen vaikuttavat $\overline{G}_2$ alas ja $\overline{T}_2$ ylös.

<svg data-fig="esimerkki" viewBox="0 0 600 640" role="img" aria-label="Esimerkin kärry ja riippuva punnus. Vasemmalla on tilannekuva: pöydällä oleva kärry ja lanka väkipyörän yli riippuvaan punnukseen. Kärryn yllä on sininen nopeus ja oranssi kiihtyvyys oikealle. Oikealla ylhäällä on kärryn voimakuvio: paino G1 alas, yhtä pitkä tukivoima N ylös ja jännitysvoima T1 oikealle. Oikealla alhaalla on riippuvan punnuksen voimakuvio: paino G2 alas ja lyhyempi jännitysvoima T2 ylös. Nuolet T1 ja T2 ovat yhtä pitkät." style="max-width:100%;font-size:24px">
  <foreignObject x="77.5" y="7.5" width="145" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{tilannekuva}$</div></foreignObject>
  <rect x="20" y="240" width="214" height="12" rx="2" fill="#e9c98a" stroke="#a97a35" stroke-width="2.5"/>
  <rect x="28" y="252" width="12" height="108" fill="#e9c98a" stroke="#a97a35" stroke-width="2.5"/>
  <rect x="190" y="252" width="12" height="108" fill="#e9c98a" stroke="#a97a35" stroke-width="2.5"/>
  <line x1="10" y1="360" x2="290" y2="360" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <circle cx="244" cy="228" r="12" fill="#c4ccd4" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="244" cy="228" r="7" fill="#ffffff" stroke="#8a96a3" stroke-width="1.5"/>
  <circle cx="244" cy="228" r="2.5" fill="#1f2933"/>
  <rect x="226" y="236" width="12" height="10" fill="#8a96a3" stroke="#1f2933" stroke-width="1.5"/>
  <rect x="70" y="210" width="60" height="18" rx="3" fill="#d0e6fb" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="83" cy="233" r="7" fill="#1f2933"/>
  <circle cx="117" cy="233" r="7" fill="#1f2933"/>
  <circle cx="83" cy="233" r="3" fill="#c4ccd4"/>
  <circle cx="117" cy="233" r="3" fill="#c4ccd4"/>
  <rect x="82" y="196" width="36" height="14" rx="2" fill="#6c757d" stroke="#1f2933" stroke-width="2.5"/>
  <path d="M130,220 H244 A12,12 0 0 1 256,228 V300" fill="none" stroke="#b8622d" stroke-width="2.5" stroke-linejoin="round"/>
  <rect x="244" y="300" width="24" height="32" rx="3" fill="#6c757d" stroke="#1f2933" stroke-width="2.5"/>
  <line x1="256" y1="300" x2="256" y2="296" stroke="#b8622d" stroke-width="2.5" stroke-linecap="butt"/>
  <line x1="82" y1="188" x2="140" y2="188" stroke="#1971c2" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M129,194.5 L142,188 L129,181.5" fill="none" stroke="#1971c2" stroke-width="2.5" stroke-linejoin="round"/>
  <foreignObject x="147.5" y="169.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <line x1="82" y1="148" x2="120" y2="148" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M109,154.5 L122,148 L109,141.5" fill="none" stroke="#e8590c" stroke-width="2.5" stroke-linejoin="round"/>
  <foreignObject x="127.5" y="129.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#e8590c">$\overline{a}$</div></foreignObject>
  <foreignObject x="35.5" y="199.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$m_1$</div></foreignObject>
  <foreignObject x="197.5" y="289.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$m_2$</div></foreignObject>
  <line x1="300" y1="12" x2="300" y2="632" stroke="#c9c2b2" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 6"/>
  <line x1="310" y1="422" x2="590" y2="422" stroke="#c9c2b2" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 6"/>
  <foreignObject x="312" y="7.5" width="208" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$\text{voimakuvio: kärry}$</div></foreignObject>
  <foreignObject x="312" y="427.5" width="220" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$\text{voimakuvio: punnus}$</div></foreignObject>
  <rect x="400" y="200" width="80" height="40" fill="#f6f1e6" stroke="#1f2933" stroke-width="2.5"/>
  <line x1="440" y1="220" x2="440" y2="379.5" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M440,396.5 L432,378.5 L448,378.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="439.5" y="378" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{G}_{1}$</div></foreignObject>
  <line x1="418" y1="240" x2="418" y2="80.5" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M418,63.5 L426,81.5 L410,81.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="379.5" y="51" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{N}$</div></foreignObject>
  <line x1="480" y1="214" x2="513.5" y2="214" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M530.5,214 L512.5,222 L512.5,206 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="530" y="201.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{T}_{1}$</div></foreignObject>
  <rect x="420" y="534" width="40" height="20" fill="#f6f1e6" stroke="#1f2933" stroke-width="2.5"/>
  <line x1="440" y1="544" x2="440" y2="597.5" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M440,614.5 L432,596.5 L448,596.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="439.5" y="602" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{G}_{2}$</div></foreignObject>
  <line x1="440" y1="534" x2="440" y2="500.5" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M440,483.5 L448,501.5 L432,501.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="439.5" y="471" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{T}_{2}$</div></foreignObject>
</svg>

<!-- vaihe -->

**Kaava ratkaistuna.** Kuvioista luetaan kaksi liikeyhtälöä, ja ne ratkaistaan:
```latex
\begin{aligned}
&T = m_1 a \\
&m_2 g - T = m_2 a \\
&m_2 g = (m_1 + m_2) a \\
&a = \frac{m_2 g}{m_1 + m_2} \\
&T = m_1 a
\end{aligned}
```

<!-- vaihe -->

**Yksikkömuunnokset.** Niitä ei tarvita. Massat ovat kilogrammoina, ja $\tfrac{\text{kg} \cdot \text{m/s}^2}{\text{kg}} = \text{m/s}^2$.

<!-- vaihe -->

**Sijoitus.** Sijoitetaan lukuarvot yksikköineen:
```latex
\begin{aligned}
&a = \frac{m_2 g}{m_1 + m_2} \\
&\phantom{a} = \frac{0{,}60\,\text{kg} \cdot 9{,}81\,\text{m/s}^2}{1{,}5\,\text{kg} + 0{,}60\,\text{kg}} \\
&\phantom{a} \approx 2{,}80\,\text{m/s}^2 \\[4pt]
&T = m_1 a = 1{,}5\,\text{kg} \cdot 2{,}803\,\text{m/s}^2 \\
&\phantom{T} \approx 4{,}20\,\text{N}
\end{aligned}
```

<!-- vaihe -->

**Tulos.** Kärryn kiihtyvyys on $a \approx 2{,}8\,\text{m/s}^2$ ja langan jännitysvoima on $T \approx 4{,}2\,\text{N}$. Tuloksessa on kaksi merkitsevää numeroa, koska massoissa $1{,}5\,\text{kg}$ ja $0{,}60\,\text{kg}$ on kaksi merkitsevää numeroa.

<!-- vaihe -->

**Järkevyys.** Punnuksen paino on $m_2 g \approx 5{,}9\,\text{N}$. Jännitysvoima $4{,}2\,\text{N}$ on sitä pienempi, kuten pitääkin. Punnuksen kokonaisvoima on $5{,}886\,\text{N} - 4{,}204\,\text{N} \approx 1{,}68\,\text{N}$. Se on yhtä suuri kuin $m_2 a = 0{,}60\,\text{kg} \cdot 2{,}803\,\text{m/s}^2 \approx 1{,}68\,\text{N}$. Kiihtyvyys on pienempi kuin $g$, koska punnus kiihdyttää myös kärryä. Jos kärryä ei olisi, punnus putoaisi kiihtyvyydellä $g$.

## Yleinen virhekäsitys
Usein ajatellaan, että kärryä vetää riippuvan punnuksen paino. Silloin jännitysvoima olisi $m_2 g$. Kärryä vetää kuitenkin lanka, ja langan voima on $T$. Vain silloin, kun kappaleet eivät kiihdy, on $T = m_2 g$. Näin on esimerkiksi silloin, kun kärryä pidetään paikallaan. Kun punnus laskee kiihtyen, punnuksen kokonaisvoiman $G_2 - T = m_2 a$ on osoitettava alas. Siksi $T < m_2 g$.

Toinen virhe on pitää voimia $\overline{T}_1$ ja $\overline{T}_2$ voimana ja vastavoimana. Ne vaikuttavat eri kappaleisiin, ja ne kuuluvat eri vuorovaikutuksiin: toinen lanka–kärry-parin ja toinen lanka–punnus-parin voimia. Ne ovat yhtä suuret, koska lanka on kevyt ja väkipyörä on kevyt ja kitkaton. Ne eivät ole yhtä suuret siksi, että ne olisivat saman vuorovaikutusparin voimia. Kolmas virhe on ajatella, että raskaampi kappale kiihtyy enemmän. Venymättömän langan päissä olevilla kappaleilla on sama kiihtyvyys.

## Tiivistelmä
- Langalla tai väkipyörän yli kytketyillä kappaleilla on kummallakin oma voimakuvio ja oma liikeyhtälö $\Sigma F = ma$. Positiivinen suunta valitaan kullekin kappaleelle kiihtyvyyden suuntaan. Jos suuntaa ei tiedetä, sen saa olettaa: negatiivinen ratkaisu kertoo, että kiihtyvyys on vastakkainen.
- Kevyt, venymätön lanka ja kevyt, kitkaton, paikallaan oleva väkipyörä antavat kappaleille saman kiihtyvyyden $a$ ja yhtä suuret jännitysvoimat $T_1 = T_2 = T$.
- Kärrylle ja riippuvalle punnukselle, kun pöydän kitka ja ilmanvastus jätetään huomiotta, $a = \frac{m_2}{m_1 + m_2}\,g$ ja $T = \frac{m_1 m_2}{m_1 + m_2}\,g$. Kahdelle riippuvalle kappaleelle $a = \frac{m_2 - m_1}{m_1 + m_2}\,g$ ja $T = \frac{2 m_1 m_2}{m_1 + m_2}\,g$.
- Kiihtyvän riippuvan kappaleen jännitysvoima ei ole sen paino. Kärryn ja punnuksen tapauksessa $T < m_2 g$. Kahdella riippuvalla kappaleella $T$ on painojen välissä.
- Jännitysvoimat $\overline{T}_1$ ja $\overline{T}_2$ vaikuttavat eri kappaleisiin. Ne eivät ole voima ja vastavoima.
