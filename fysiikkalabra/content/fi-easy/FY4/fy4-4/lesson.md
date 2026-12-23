# Newtonin toinen laki

> **Miksi** täyteen lastattu kuorma-auto lähtee liikennevaloista hitaammin kuin tyhjä auto, vaikka moottori on sama?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Kuvitus: maantien liikennevalot ovat juuri vaihtuneet vihreiksi. Kaksi samanlaista kuorma-autoa on lähtenyt liikkeelle vierekkäisiltä kaistoilta. Lähempänä on auto, jonka kuormana on paljon tukkeja. Se on vasta päässyt pysäytysviivan yli. Kauempana oleva tyhjä auto on jo selvästi edellä. Taustalla on metsää ja peltoa." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy4/fy4-4-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Ydinajatus

### Kokonaisvoima muuttaa nopeutta
Luvussa *Vuorovaikutus ja voima: Newtonin ensimmäinen ja kolmas laki* opit, että kappaleen nopeus ei muutu, kun siihen vaikuttavat voimat kumoavat toisensa. Silloin kappale on levossa tai liikkuu suoraan tasaisella nopeudella. Jos voimat eivät kumoa toisiaan, nopeus muuttuu. Kappale kiihtyy, hidastuu tai kääntyy. Nopeuden muutoksen ratkaisee kaikkien voimien yhteisvaikutus, ei yksi voima. Sitä sanotaan **kokonaisvoimaksi** $\Sigma\overline{F}$. Kokonaisvoima on voimien vektorisumma. Vektorisumma tarkoittaa, että voimien suunnat otetaan huomioon, eikä voimia vain lasketa yhteen.

Kuvan vasemmalla puolella laatikko on levossa lattialla. Paino $\overline{G}$ ja lattian tukivoima $\overline{N}$ ovat yhtä suuret ja vastakkaiset. Siksi kokonaisvoima on nolla. Oikealla puolella laatikkoa vedetään narulla. Pystysuorat voimat kumoavat edelleen toisensa. Vaakasuunnassa narun jännitysvoima $\overline{T}$ on kuitenkin suurempi kuin lattian kitkavoima $\overline{F}_\mu$. Kokonaisvoima osoittaa oikealle, ja laatikko kiihtyy oikealle.

<svg data-fig="kokonaisvoima" viewBox="0 0 600 420" role="img" aria-label="Kaksi tilannetta. Vasemmalla laatikko on levossa lattialla. Voimakuviossa laatikko on suorakulmio. Paino G lähtee keskipisteestä alas, ja lattian tukivoima N lähtee alapinnasta ylös. Nuolet ovat yhtä pitkät. Oikealla samaa laatikkoa vedetään narulla vaakasuoraan oikealle. Tilannekuvassa laatikon yllä on oranssi kiihtyvyysnuoli oikealle. Voimakuviossa paino ja tukivoima ovat yhtä pitkät. Narun jännitysvoima T osoittaa oikealle. Lattian kitkavoima lähtee alapinnan takakulmasta vasemmalle, ja se on kolmasosa jännitysvoiman pituudesta. Erillään on vihreä ontto nuoli oikealle. Se on kokonaisvoima: jännitysvoiman ja kitkan erotus. Nuolet ovat mittakaavassa." style="max-width:100%;font-size:24px">
  <image href="pics/fy4/fy4-4-kokonaisvoima.webp" x="0" y="0" width="600" height="425" preserveAspectRatio="none"/>
  <foreignObject x="102.5" y="5.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{levossa}$</div></foreignObject>
  <foreignObject x="153.5" y="326" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <foreignObject x="170.5" y="209" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{N}$</div></foreignObject>
  <foreignObject x="396" y="5.5" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{vedetään}$</div></foreignObject>
  <foreignObject x="423.5" y="326" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <foreignObject x="440.5" y="209" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{N}$</div></foreignObject>
  <foreignObject x="517.5" y="253.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{T}$</div></foreignObject>
  <foreignObject x="333.5" y="301.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{F}_{\mu}$</div></foreignObject>
  <foreignObject x="437.5" y="33.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#e8590c">$\overline{a}$</div></foreignObject>
  <foreignObject x="513.5" y="345.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#2b8a3e">$\Sigma\overline{F}$</div></foreignObject>
</svg>

```pysahdy
Laatikkoa vedetään narulla oikealle, ja sen vauhti kasvaa. Kumpi vaakasuuntainen voima on suurempi, narun voima vai kitka?
---
Narun voima on suurempi. Siksi kokonaisvoima ei ole nolla, vaan se osoittaa oikealle.
```

### Massa vastustaa nopeuden muutosta
Simulaation mallin arvot kärrylle näyttävät kaksi sääntöä. Kun kokonaisvoima kaksinkertaistuu, kiihtyvyys kaksinkertaistuu. Kiihtyvyys on siis suoraan verrannollinen kokonaisvoimaan. Kun sama kokonaisvoima vaikuttaa kärryyn, jonka massa on kaksi kertaa suurempi, kiihtyvyys puolittuu. Massa kertoo kappaleen hitaudesta, eli siitä, kuinka vaikeaa sen nopeutta on muuttaa. Kuvaajassa kummankin massan tulos on suora, joka kulkee origon kautta. Raskaamman kärryn suora on puolet loivempi.

<svg data-fig="kuvaaja" viewBox="0 0 600 360" role="img" aria-label="Kuvaaja mittakaavassa. Vaaka-akselilla on kokonaisvoima newtoneina, 0–3. Pystyakselilla on kiihtyvyys, 0–6 metriä sekunnin neliölle. Kuvassa on kaksi suoraa origon kautta, ja kummallakin on kolme pistettä. Massalla 0,50 kilogrammaa pisteet ovat 1 N ja 2, 2 N ja 4 sekä 3 N ja 6. Massalla 1,0 kilogrammaa pisteet ovat 1 N ja 1, 2 N ja 2 sekä 3 N ja 3. Katkoviivat näyttävät, että kokonaisvoimalla 2 N kevyemmän kärryn kiihtyvyys on 4 ja raskaamman kärryn 2." style="max-width:100%;font-size:24px">
  <line x1="138.5" y1="300" x2="138.5" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="186.5" y1="300" x2="186.5" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="235" y1="300" x2="235" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="283.5" y1="300" x2="283.5" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="331.5" y1="300" x2="331.5" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="380" y1="300" x2="380" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="90" y1="261.5" x2="380" y2="261.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="90" y1="223.5" x2="380" y2="223.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="90" y1="185" x2="380" y2="185" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="90" y1="146.5" x2="380" y2="146.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="90" y1="108.5" x2="380" y2="108.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="90" y1="70" x2="380" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="89" y1="300" x2="394" y2="300" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M406,300 L393,306 L393,294 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="90" y1="301" x2="90" y2="56" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M90,44 L96,57 L84,57 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="138.5" y1="300" x2="138.5" y2="307" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="186.5" y1="300" x2="186.5" y2="307" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="176.5" y="309.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$1$</div></foreignObject>
  <line x1="235" y1="300" x2="235" y2="307" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="283.5" y1="300" x2="283.5" y2="307" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="273.5" y="309.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2$</div></foreignObject>
  <line x1="331.5" y1="300" x2="331.5" y2="307" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="380" y1="300" x2="380" y2="307" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="370" y="309.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$3$</div></foreignObject>
  <line x1="83" y1="261.5" x2="90" y2="261.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="58" y="247" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$1$</div></foreignObject>
  <line x1="83" y1="223.5" x2="90" y2="223.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="58" y="209" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$2$</div></foreignObject>
  <line x1="83" y1="185" x2="90" y2="185" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="58" y="170.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$3$</div></foreignObject>
  <line x1="83" y1="146.5" x2="90" y2="146.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="58" y="132" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$4$</div></foreignObject>
  <line x1="83" y1="108.5" x2="90" y2="108.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="58" y="94" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$5$</div></foreignObject>
  <line x1="83" y1="70" x2="90" y2="70" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="58" y="55.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$6$</div></foreignObject>
  <foreignObject x="60" y="305.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$0$</div></foreignObject>
  <foreignObject x="412" y="285.5" width="74" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\Sigma F\ (\text{N})$</div></foreignObject>
  <foreignObject x="80" y="13.5" width="99" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$a\ (\text{m/s}^2)$</div></foreignObject>
  <line x1="283.5" y1="146.5" x2="283.5" y2="300" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="90" y1="146.5" x2="283.5" y2="146.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="283.5" y1="223.5" x2="283.5" y2="300" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="90" y1="223.5" x2="283.5" y2="223.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <polyline points="90,300 380,70" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <polyline points="90,300 380,185" fill="none" stroke="#b8622d" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <circle cx="186.5" cy="223.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="186.5" cy="261.5" r="6.5" fill="#b8622d" stroke="#ffffff" stroke-width="2"/>
  <circle cx="283.5" cy="146.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="283.5" cy="223.5" r="6.5" fill="#b8622d" stroke="#ffffff" stroke-width="2"/>
  <circle cx="380" cy="70" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="380" cy="185" r="6.5" fill="#b8622d" stroke="#ffffff" stroke-width="2"/>
  <foreignObject x="394" y="55.5" width="120" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$m = 0{,}50\,\text{kg}$</div></foreignObject>
  <foreignObject x="394" y="170.5" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#b8622d">$m = 1{,}0\,\text{kg}$</div></foreignObject>
</svg>

Tästä saadaan vastaus alun kysymykseen. Moottori pyörittää vetäviä pyöriä, ja tie työntää renkaita eteenpäin. Tämä voima on yhtä suuri lastatussa ja tyhjässä autossa. Lastatun auton massa on paljon suurempi, joten sen kiihtyvyys jää pieneksi. Lastin paino ei vedä autoa taaksepäin, koska tien tukivoima kumoaa sen. Raskas lasti kyllä kasvattaa renkaiden vierimisvastusta, mutta pääsyy hitaaseen lähtöön on suuri massa.

```pysahdy
Sama kokonaisvoima vaikuttaa tyhjään ja täyteen kauppakärryyn. Kumpi kiihtyy enemmän ja miksi?
---
Tyhjä kärry, koska sen massa on pienempi. Suuri massa vastustaa enemmän nopeuden muuttumista. Kaksinkertainen massa puolittaa kiihtyvyyden.
```

## Kaava: Newtonin toinen laki
Newtonin toinen laki eli dynamiikan peruslaki kokoaa havainnot yhteen yhtälöön:
```kaavat
Newtonin 2. laki (dynamiikan peruslaki) :: \Sigma\overline{F} = m\overline{a}
```
Tässä $\Sigma\overline{F}$ on kappaleeseen vaikuttavien voimien vektorisumma eli kokonaisvoima ($\text{N}$), $m$ on kappaleen massa ($\text{kg}$) ja $\overline{a}$ on kappaleen kiihtyvyys ($\text{m/s}^2$). Voiman yksikkö määritellään tämän lain avulla. Yksi newton on voima, joka antaa yhden kilogramman massalle kiihtyvyyden $1\,\text{m/s}^2$. Siis $1\,\text{N} = 1\,\text{kg}\cdot\text{m/s}^2$.

### Kokonaisvoima osoittaa kiihtyvyyden suuntaan
Laki on vektoriyhtälö. Kokonaisvoima ja kiihtyvyys osoittavat aina samaan suuntaan. Nopeus voi osoittaa toiseen suuntaan. Kuvassa nosturi pitää laatikkoa köyden varassa. Kun laatikko nousee ja nopeus kasvaa, köyden voima on suurempi kuin paino. Silloin kokonaisvoima osoittaa ylös. Kun laatikko nousee ja nopeus pienenee, köyden voima on pienempi kuin paino. Silloin kokonaisvoima ja kiihtyvyys osoittavat alas, vaikka laatikko liikkuu yhä ylöspäin. Kun laatikko on levossa tai nousee tasaisella nopeudella, köyden voima ja paino ovat yhtä suuret.

<svg data-fig="nosturi" viewBox="0 0 600 620" role="img" aria-label="Neljä tilannetta, joissa nosturin köysi pitää laatikkoa. Jokaisessa on vasemmalla tilannekuva ja oikealla laatikon voimakuvio. Voimakuviossa laatikko on suorakulmio. Paino G lähtee keskipisteestä alas, ja köyden jännitysvoima T lähtee yläpinnasta ylös. Voimakuvion vieressä on sininen nopeusnuoli ja oranssi kiihtyvyysnuoli, jos ne eivät ole nollia. Vasemmalla ylhäällä laatikko on levossa. Nopeus v ja kiihtyvyys a ovat nollia, ja nuolet T ja G ovat yhtä pitkät. Oikealla ylhäällä laatikko nousee tasaisella nopeudella. Nopeus osoittaa ylös, a on nolla ja nuolet ovat yhtä pitkät. Vasemmalla alhaalla laatikko nousee ja nopeus kasvaa. Nopeus ja kiihtyvyys osoittavat ylös, ja T on pidempi kuin G. Oikealla alhaalla laatikko nousee ja nopeus pienenee. Nopeus osoittaa ylös, mutta kiihtyvyys osoittaa alas, ja T on lyhyempi kuin G." style="max-width:100%;font-size:24px">
  <image href="pics/fy4/fy4-4-nosturi.webp" x="1.2" y="1.2" width="597" height="618.2" preserveAspectRatio="none"/>
  <foreignObject x="102.5" y="7.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{levossa}$</div></foreignObject>
  <foreignObject x="185.5" y="249.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <foreignObject x="185.5" y="83.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{T}$</div></foreignObject>
  <foreignObject x="224" y="135.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$v = 0$</div></foreignObject>
  <foreignObject x="224" y="185.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$a = 0$</div></foreignObject>
  <foreignObject x="358.5" y="7.5" width="183" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{tasainen nopeus}$</div></foreignObject>
  <foreignObject x="485.5" y="249.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <foreignObject x="485.5" y="83.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{T}$</div></foreignObject>
  <foreignObject x="519.5" y="105.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <foreignObject x="524" y="229.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$a = 0$</div></foreignObject>
  <foreignObject x="71" y="317.5" width="158" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{nopeus kasvaa}$</div></foreignObject>
  <foreignObject x="185.5" y="559.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <foreignObject x="185.5" y="369.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{T}$</div></foreignObject>
  <foreignObject x="219.5" y="415.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <foreignObject x="255.5" y="431.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#e8590c">$\overline{a}$</div></foreignObject>
  <foreignObject x="358.5" y="317.5" width="183" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{nopeus pienenee}$</div></foreignObject>
  <foreignObject x="485.5" y="559.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <foreignObject x="485.5" y="417.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{T}$</div></foreignObject>
  <foreignObject x="519.5" y="415.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <foreignObject x="555.5" y="509.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#e8590c">$\overline{a}$</div></foreignObject>
</svg>

```pysahdy
Laatikko nousee köyden varassa ja hidastuu. Mihin suuntaan kokonaisvoima osoittaa?
---
Alaspäin. Kokonaisvoima osoittaa aina samaan suuntaan kuin kiihtyvyys, ja hidastuvalla nousulla kiihtyvyys osoittaa alaspäin. Köyden voima on painoa pienempi.
```

### Ensin voimat, sitten yhtälö
Kun lakia käytetään laskussa, edetään aina samassa järjestyksessä. Valitaan kappale ja piirretään sen voimakuvio. Voimakuvio on kuva, jossa on kaikki kappaleeseen vaikuttavat voimat. Jokaisella voimalla on aiheuttaja: Maa, köysi, alusta tai vetäjä. Sitten valitaan positiivinen suunta, yleensä kiihtyvyyden suunta. Vasta sen jälkeen kirjoitetaan kokonaisvoima voimista etumerkkeineen ja asetetaan se yhtä suureksi kuin $ma$. Nosturin laatikolle saadaan $T - G = ma$, kun ylöspäin on positiivinen suunta. Luvussa *Voimakuvio ja voimien yhteisvaikutus* sama tapa toimii myös vinoille voimille.

## Esimerkki
Rakennusnosturi nostaa betonielementtiä, jonka massa on $480\,\text{kg}$. Köyden jännitysvoima on $5{,}20\,\text{kN}$. Kuinka suuri on elementin kiihtyvyys, ja mihin suuntaan se osoittaa? Ilmanvastus jätetään huomiotta.

<!-- vaihe -->

**Tunnetut ja kysytty.** $m = 480\,\text{kg}$, $T = 5{,}20\,\text{kN}$ ja $g = 9{,}81\,\text{m/s}^2$.

Kysytään kiihtyvyyttä $a$ ja sen suuntaa.

<!-- vaihe -->

**Periaate.** Kappaleeksi valitaan betonielementti. Siihen vaikuttavat Maa (paino) ja köysi (jännitysvoima). Newtonin toisen lain mukaan kiihtyvyyden määrää näiden voimien summa. Köyden voima ei yksin kiihdytä elementtiä, koska suurin osa siitä menee painon kannattelemiseen.

<!-- vaihe -->

**Voimakuvio.** Elementti piirretään suorakulmiona. Paino $\overline{G}$ lähtee keskipisteestä alas, ja köyden jännitysvoima $\overline{T}$ lähtee yläpinnasta ylös. Positiiviseksi suunnaksi valitaan ylös.

<svg data-fig="esimerkki" viewBox="0 0 600 360" role="img" aria-label="Betonielementin voimakuvio. Elementti on suorakulmio. Köyden jännitysvoima T lähtee yläpinnasta ylös, ja paino G lähtee keskipisteestä alas. Nuoli T on vähän pidempi kuin nuoli G. Oikealla erillään on oranssi kiihtyvyysnuoli ylös. Oikealla on myös pieni nuoli y ylös, joka näyttää positiivisen suunnan: ylös. Vasemmalla on tilannekuva, jossa nosturin koukku nostaa betonielementtiä köydellä." style="max-width:100%;font-size:24px">
  <defs><linearGradient id="fy44-ex-elem" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9c98a"/><stop offset="1" stop-color="#d9b26a"/></linearGradient></defs>
  <line x1="110" y1="20" x2="110" y2="138" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <path d="M110,138 q-14,5 -12,19 q5,12 17,7" fill="none" stroke="#6c757d" stroke-width="5" stroke-linejoin="round"/>
  <line x1="104" y1="168" x2="66" y2="200" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="116" y1="168" x2="154" y2="200" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <rect x="46" y="200" width="128" height="60" rx="2" fill="url(#fy44-ex-elem)" stroke="#1f2933" stroke-width="2.5"/>
  <line x1="46" y1="220" x2="174" y2="220" stroke="#a97a35" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="46" y1="240" x2="174" y2="240" stroke="#a97a35" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="8" y1="296" x2="212" y2="296" stroke="#a97a35" stroke-width="3" stroke-linecap="butt"/>
  <foreignObject x="37.5" y="335.5" width="145" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{tilannekuva}$</div></foreignObject>
  <foreignObject x="333.5" y="335.5" width="133" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{voimakuvio}$</div></foreignObject>
  <line x1="228" y1="20" x2="228" y2="340" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="4 5"/>
  <rect x="285" y="165" width="110" height="50" fill="#f6f1e6" stroke="#1f2933" stroke-width="2.5"/>
  <line x1="340" y1="165" x2="340" y2="47" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M340,30 L348,48 L332,48 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="349.5" y="27.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{T}$</div></foreignObject>
  <line x1="340" y1="190" x2="340" y2="295.5" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M340,312.5 L332,294.5 L348,294.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="349.5" y="292" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="470" y1="220" x2="470" y2="162" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M476.5,173 L470,160 L463.5,173" fill="none" stroke="#e8590c" stroke-width="2.5" stroke-linejoin="round"/>
  <foreignObject x="453.5" y="119.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#e8590c">$\overline{a}$</div></foreignObject>
  <line x1="560" y1="300" x2="560" y2="245" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <path d="M560,236 L564.5,246 L555.5,246 Z" fill="#6b7480" stroke-linejoin="round"/>
  <foreignObject x="550" y="203.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$y$</div></foreignObject>
</svg>

<!-- vaihe -->

**Kaava ratkaistuna.** Lähdetään Newtonin toisesta laista $\Sigma F = ma$. Kuviosta kokonaisvoima on $T - mg$, ja sitten ratkaistaan kiihtyvyys:
```latex
\begin{aligned}
\Sigma F &= ma \\
T - mg &= ma \\
a &= \frac{T - mg}{m}
\end{aligned}
```

<!-- vaihe -->

**Yksikkömuunnokset.** Jännitysvoima muutetaan newtoneiksi: $5{,}20\,\text{kN} = 5{,}20\cdot 1000\,\text{N} = 5200\,\text{N}$.

<!-- vaihe -->

**Sijoitus.** Lasketaan ensin paino ja sitten kiihtyvyys:
```latex
\begin{aligned}
a &= \frac{T - mg}{m} \\
mg &= 480\,\text{kg}\cdot 9{,}81\,\text{m/s}^2 \\
&= 4708{,}8\,\text{N} \\
a &= \frac{5200\,\text{N} - 4708{,}8\,\text{N}}{480\,\text{kg}} \\
&\approx 1{,}02\,\text{m/s}^2
\end{aligned}
```

<!-- vaihe -->

**Tulos.** Kiihtyvyys on $a \approx 1{,}02\,\text{m/s}^2$ ylöspäin. Kaikissa lähtöarvoissa on kolme merkitsevää numeroa: massa $480\,\text{kg}$, jännitysvoima $5{,}20\,\text{kN}$ ja putoamiskiihtyvyys $9{,}81\,\text{m/s}^2$. Siksi tuloksessakin on kolme merkitsevää numeroa.

<!-- vaihe -->

**Järkevyys.** Köyden voima on vain noin kymmenen prosenttia suurempi kuin paino $4{,}71\,\text{kN}$. Siksi kiihtyvyyden pitää olla noin kymmenesosa putoamiskiihtyvyydestä: $0{,}1\cdot 9{,}81\,\text{m/s}^2 \approx 1\,\text{m/s}^2$. Jos painon unohtaisi, tulos olisi $5200\,\text{N} : 480\,\text{kg} \approx 10{,}8\,\text{m/s}^2$. Se olisi väärin. Elementtiin vaikuttaa köyden voiman lisäksi paino alaspäin, ja kiihtyvyys riippuu näiden voimien summasta.

Ajatellaan esimerkiksi elementtiä, joka nousee tasaisella nopeudella. Silloin köysi vetää sitä painon suuruisella voimalla, ja voimat kumoavat toisensa. Painon unohtava lasku antaisi silti kiihtyvyydeksi noin $9{,}8\,\text{m/s}^2$.

## Yleinen virhekäsitys
Moni ajattelee, että liikkeen suuntaan vaikuttaa aina voima ja että kokonaisvoima osoittaa liikkeen suuntaan. Kokonaisvoima osoittaa kuitenkin kiihtyvyyden suuntaan. Kun ilmanvastus jätetään huomiotta, ylöspäin heitetty pallo nousee, vaikka siihen vaikuttaa vain alaspäin osoittava paino. Siksi pallo hidastuu. Kun liike hidastuu, kokonaisvoima osoittaa nopeutta vastaan. Toinen virhe on ajatella, että vakiovoima pitää nopeuden vakiona. Kun kokonaisvoima on vakio eikä nolla, nopeus muuttuu tasaisesti. Kolmas virhe on sekoittaa massa ja paino. Vaakasuoralla radalla paino ei vastusta liikettä, koska tukivoima kumoaa sen. Kiihtyvyyttä pienentää massa.

## Tiivistelmä
- Kun kokonaisvoima on nolla, nopeus ei muutu. Kun kokonaisvoima ei ole nolla, kappale kiihtyy kokonaisvoiman suuntaan.
- Newtonin toinen laki on $\Sigma\overline{F} = m\overline{a}$. Kiihtyvyys on suoraan verrannollinen kokonaisvoimaan ja kääntäen verrannollinen massaan.
- Kokonaisvoima osoittaa kiihtyvyyden suuntaan. Se ei aina ole nopeuden suunta: kun liike hidastuu, kokonaisvoima osoittaa nopeutta vastaan.
- Ensin piirretään voimakuvio ja valitaan positiivinen suunta. Sitten kirjoitetaan $\Sigma F = ma$ etumerkkeineen.
- Voiman yksikkö on $1\,\text{N} = 1\,\text{kg}\cdot\text{m/s}^2$.
