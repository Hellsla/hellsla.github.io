# Mekaaninen energia ja liikemäärä

> **Miksi** kaksi junanvaunua kytkeytyy yhteen ja jatkaa sitten hitaammin kuin ennen, vaikka mikään ei jarruta niitä?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Kuvitus: talvinen ratapiha metsän keskellä kirkkaana päivänä. Vasemmalla on punaruskea katettu tavaravaunu. Se rullaa oikealle, ja sen takana on liikeviivoja. Oikealla seisoo samanlainen vaunu. Rullaava vaunu kytkeytyy siihen pian. Raiteiden yllä on sähköradan pylväitä ja ajojohdin. Taustalla on kuusimetsää ja lumipenkkoja." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-sailymislait-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Ydinajatus

Suuri osa mekaniikan koetehtävistä ratkeaa kahdella säilymislailla. Säilymislaki kertoo, mikä pysyy samana. **Energia säilyy aina.** Mekaaninen energia muuttuu sisäenergiaksi, kun kitka, ilmanvastus tai kappaleen muodonmuutos tekee työtä. Kokonaisenergia pysyy kuitenkin samana. **Liikemäärä säilyy**, kun systeemiin vaikuttavien ulkoisten voimien summa on nolla. Liikemäärä säilyy myös silloin, kun ulkoisten voimien impulssi on törmäyksen aikana niin pieni, ettei sillä ole merkitystä.

```pysahdy
Milloin liikemäärä säilyy? Miksi mekaaninen energia voi silti vähentyä?
---
Liikemäärä säilyy, kun ulkoisten voimien summa on nolla. Se säilyy myös, kun ulkoisten voimien impulssi on hyvin pieni. Mekaaninen energia vähenee, kun kitka tai ilmanvastus muuttaa sitä sisäenergiaksi. Kokonaisenergia säilyy.
```

<svg data-fig="kartta" viewBox="0 0 380 1958" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Katso ensin tehtävän tunnusmerkki. Jokaisen tunnusmerkin alla on tilannekuva. Ei kitkaa, vain painovoima: mekaaninen energia säilyy, eli alun potentiaali- ja liike-energian summa on yhtä suuri kuin lopun. Kuvassa pallo on radan korkeimmassa kohdassa korkeudella h ja radan alapäässä, jossa sen nopeus on suuri. Kitka tai moottori tekee työtä: energiaperiaate, jossa alun mekaaniseen energiaan lisätään muiden voimien työ. Kuvassa laatikkoa vedetään oikealle voimalla F matka s ja kitka F mu vaikuttaa vasemmalle. Kappale liikkuu: liike-energia on puolet m v toiseen. Kuvassa on massan m laatikko, joka liikkuu nopeudella v oikealle. Korkeus muuttuu: potentiaalienergia on m g h. Kuvassa massan m laatikko on korkeudella h ja siihen vaikuttaa paino G alas. Törmäys tai räjähdys: liikemäärä säilyy, ennen on yhtä suuri kuin jälkeen. Kuvassa kaksi vaunua, massat m yksi ja m kaksi, liikkuvat toisiaan kohti nopeuksilla v yksi ja v kaksi. Kimmoisa törmäys: myös liike-energia säilyy, sen muutos on nolla. Kuvassa kaksi kimmoisaa palloa kimpoaa törmäyksen jälkeen erilleen nopeuksilla v yksi ja v kaksi. Voima vaikuttaa tietyn ajan: impulssi on liikemäärän muutos. Kuvassa pallo osuu seinään nopeudella v ja palaa takaisin nopeudella v pilkku, ja seinä vaikuttaa palloon voimalla F. Teho tai hyötysuhde kysytään: hyötysuhde on antoteho jaettuna ottotehoon. Kuvassa leveä nuoli, ottoteho P o, jakautuu kapeaksi antotehon nuoleksi P a ja harmaaksi hukkatehon nuoleksi." style="max-width:100%;font-size:21px">
  <line x1="14" y1="80" x2="14" y2="1846" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="8" y="8" width="364" height="72" rx="12" fill="#f1dfb5" stroke="#d9b26a" stroke-width="2.5"/>
  <foreignObject x="25" y="21.5" width="330" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:21px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="20" y="52" width="340" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$\text{ensin tunnusmerkki, sitten laki}$</div></foreignObject>
  <line x1="14" y1="217" x2="30" y2="217" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="98" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="108.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{ei kitkaa, vain painovoima}$</div></foreignObject>
  <line x1="40" y1="138" x2="362" y2="138" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="144" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{mekaaninen energia säilyy}$</div></foreignObject>
  <rect x="44" y="170" width="230" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="173" width="222" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E_{\text{p}0} + E_{\text{k}0} = E_\text{p} + E_\text{k}$</div></foreignObject>
  <rect x="40" y="202" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,206) scale(1.6)">
  <path d="M10,14 C26,50 44,58 70,58 L134,58" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <line x1="10" y1="12" x2="118" y2="12" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="4 3"/>
  <circle cx="12" cy="10" r="5" fill="#d9b26a" stroke="#a97a35" stroke-width="2"/>
  <circle cx="60" cy="52" r="5" fill="#d9b26a" stroke="#a97a35" stroke-width="2"/>
  <line x1="70" y1="46" x2="95" y2="46" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="96" y1="46" x2="88" y2="50.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="96" y1="46" x2="88" y2="41.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="100" y="39.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <line x1="122" y1="14" x2="122" y2="58" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="118" y1="14" x2="126" y2="14" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="118" y1="58" x2="126" y2="58" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="129" y="29.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$h$</div></foreignObject>
  </g>
  <line x1="14" y1="469" x2="30" y2="469" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="350" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="360.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{kitka tai moottori tekee työtä}$</div></foreignObject>
  <line x1="40" y1="390" x2="362" y2="390" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="396" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{energiaperiaate}$</div></foreignObject>
  <rect x="44" y="422" width="290" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="425" width="282" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E_{\text{p}0} + E_{\text{k}0} + W = E_\text{p} + E_\text{k}$</div></foreignObject>
  <rect x="40" y="454" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,458) scale(1.6)">
  <line x1="8" y1="48" x2="136" y2="48" stroke="#1f2933" stroke-width="2.5" stroke-linecap="round"/>
  <line x1="12" y1="49" x2="7" y2="55" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="21" y1="49" x2="16" y2="55" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="30" y1="49" x2="25" y2="55" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="39" y1="49" x2="34" y2="55" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="48" y1="49" x2="43" y2="55" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="57" y1="49" x2="52" y2="55" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="66" y1="49" x2="61" y2="55" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="75" y1="49" x2="70" y2="55" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="84" y1="49" x2="79" y2="55" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="93" y1="49" x2="88" y2="55" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="102" y1="49" x2="97" y2="55" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="111" y1="49" x2="106" y2="55" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="120" y1="49" x2="115" y2="55" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="129" y1="49" x2="124" y2="55" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <rect x="36" y="30" width="28" height="18" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <line x1="64" y1="38" x2="93" y2="38" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M100,38 L92,41.5 L92,34.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="112" y="31.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <line x1="36" y1="48" x2="21" y2="48" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M14,48 L22,44.5 L22,51.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="11.5" y="27.5" width="25" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{F}_{\mu}$</div></foreignObject>
  <line x1="50" y1="62" x2="100" y2="62" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="50" y1="58" x2="50" y2="66" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="58" x2="100" y2="66" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="71" y="63.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$s$</div></foreignObject>
  </g>
  <line x1="14" y1="706" x2="30" y2="706" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="602" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="612.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{kappale liikkuu}$</div></foreignObject>
  <line x1="40" y1="642" x2="362" y2="642" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="648" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{liike-energia}$</div></foreignObject>
  <rect x="238" y="646" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="649" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E_\text{k} = \tfrac12 mv^2$</div></foreignObject>
  <rect x="40" y="676" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,680) scale(1.6)">
  <line x1="8" y1="50" x2="136" y2="50" stroke="#1f2933" stroke-width="2.5" stroke-linecap="round"/>
  <rect x="34" y="30" width="32" height="20" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <foreignObject x="44" y="33.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$m$</div></foreignObject>
  <line x1="70" y1="40" x2="111" y2="40" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="112" y1="40" x2="104" y2="44.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="112" y1="40" x2="104" y2="35.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="118" y="33.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  </g>
  <line x1="14" y1="928" x2="30" y2="928" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="824" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="834.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{korkeus muuttuu}$</div></foreignObject>
  <line x1="40" y1="864" x2="362" y2="864" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="870" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{potentiaalienergia}$</div></foreignObject>
  <rect x="256" y="868" width="106" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="260" y="871" width="98" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E_\text{p} = mgh$</div></foreignObject>
  <rect x="40" y="898" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,902) scale(1.6)">
  <line x1="8" y1="62" x2="136" y2="62" stroke="#1f2933" stroke-width="2.5" stroke-linecap="round"/>
  <rect x="46" y="8" width="28" height="20" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <foreignObject x="54" y="11.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$m$</div></foreignObject>
  <line x1="72" y1="28" x2="72" y2="51" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M72,58 L68.5,50 L75.5,50 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="80" y="45.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="110" y1="28" x2="110" y2="62" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="106" y1="28" x2="114" y2="28" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="106" y1="62" x2="114" y2="62" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="118" y="39.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$h$</div></foreignObject>
  <line x1="88" y1="28" x2="106" y2="28" stroke="#6b7480" stroke-width="1.2" stroke-linecap="butt" stroke-dasharray="3 3"/>
  </g>
  <line x1="14" y1="1165" x2="30" y2="1165" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1046" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1056.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{törmäys tai räjähdys}$</div></foreignObject>
  <line x1="40" y1="1086" x2="362" y2="1086" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1092" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{liikemäärä säilyy}$</div></foreignObject>
  <rect x="44" y="1118" width="210" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="1121" width="202" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\overline{p}_\text{ennen} = \overline{p}_\text{jälkeen}$</div></foreignObject>
  <rect x="40" y="1150" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1154) scale(1.6)">
  <line x1="8" y1="50" x2="136" y2="50" stroke="#1f2933" stroke-width="2.5" stroke-linecap="round"/>
  <rect x="22" y="30" width="28" height="20" rx="2" fill="#d0e6fb" stroke="#a97a35" stroke-width="2"/>
  <rect x="94" y="30" width="28" height="20" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <foreignObject x="29" y="33.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$m_1$</div></foreignObject>
  <foreignObject x="101" y="33.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$m_2$</div></foreignObject>
  <line x1="50" y1="24" x2="69" y2="24" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="70" y1="24" x2="62" y2="28.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="70" y1="24" x2="62" y2="19.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="33.5" y="5.5" width="25" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1971c2">$\overline{v}_1$</div></foreignObject>
  <line x1="94" y1="24" x2="75" y2="24" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="74" y1="24" x2="82" y2="19.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="74" y1="24" x2="82" y2="28.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="87.5" y="5.5" width="25" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1971c2">$\overline{v}_2$</div></foreignObject>
  </g>
  <line x1="14" y1="1402" x2="30" y2="1402" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1298" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1308.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{kimmoisa törmäys}$</div></foreignObject>
  <line x1="40" y1="1338" x2="362" y2="1338" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1344" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{liike-energia säilyy}$</div></foreignObject>
  <rect x="262" y="1342" width="100" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="266" y="1345" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Delta E_\text{k} = 0$</div></foreignObject>
  <rect x="40" y="1372" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1376) scale(1.6)">
  <circle cx="56" cy="37" r="10" fill="#d0e6fb" stroke="#a97a35" stroke-width="2"/>
  <circle cx="86" cy="37" r="10" fill="#d9b26a" stroke="#a97a35" stroke-width="2"/>
  <line x1="44" y1="37" x2="15" y2="37" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="14" y1="37" x2="22" y2="32.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="14" y1="37" x2="22" y2="41.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="11.5" y="17.5" width="25" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1971c2">$\overline{v}_1$</div></foreignObject>
  <line x1="98" y1="37" x2="127" y2="37" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="128" y1="37" x2="120" y2="41.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="128" y1="37" x2="120" y2="32.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="105.5" y="17.5" width="25" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1971c2">$\overline{v}_2$</div></foreignObject>
  </g>
  <line x1="14" y1="1624" x2="30" y2="1624" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1520" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1530.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{voima vaikuttaa tietyn ajan}$</div></foreignObject>
  <line x1="40" y1="1560" x2="362" y2="1560" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1566" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{impulssi}$</div></foreignObject>
  <rect x="246" y="1564" width="116" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="250" y="1567" width="108" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\overline{I} = \Delta\overline{p}$</div></foreignObject>
  <rect x="40" y="1594" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1598) scale(1.6)">
  <rect x="114" y="8" width="10" height="58" rx="1" fill="#adb5bd" stroke="#1f2933" stroke-width="2"/>
  <circle cx="105" cy="37" r="8" fill="#d9b26a" stroke="#a97a35" stroke-width="2"/>
  <line x1="30" y1="28" x2="69" y2="28" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="70" y1="28" x2="62" y2="32.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="70" y1="28" x2="62" y2="23.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="40.5" y="9.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <line x1="70" y1="48" x2="31" y2="48" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="30" y1="48" x2="38" y2="43.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="30" y1="48" x2="38" y2="52.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="37.5" y="53.5" width="25" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1971c2">$\overline{v}'$</div></foreignObject>
  <line x1="140" y1="37" x2="121" y2="37" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M114,37 L122,33.5 L122,40.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="124.5" y="15.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  </g>
  <line x1="14" y1="1846" x2="30" y2="1846" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1742" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1752.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{teho tai hyötysuhde kysytään}$</div></foreignObject>
  <line x1="40" y1="1782" x2="362" y2="1782" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1788" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{hyötysuhde}$</div></foreignObject>
  <rect x="238" y="1786" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="1789" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = P_\text{a}/P_\text{o}$</div></foreignObject>
  <rect x="40" y="1816" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1820) scale(1.6)">
  <path d="M4,45 L48,45 L48,45 L48,34 L48,23 L48,23 L4,23 Z" fill="#ffc078" stroke-linejoin="round"/>
  <path d="M48,33 L98,33 L98,38 L112,26 L98,14 L98,19 L48,19 Z" fill="#e8590c" stroke-linejoin="round"/>
  <path d="M46.5,45.5 L89,62 L88,66 L100,62 L93.5,51 L92,54.5 L49.5,38.5 Z" fill="#d0d5da" stroke-linejoin="round"/>
  <foreignObject x="14.5" y="7.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$P_\text{o}$</div></foreignObject>
  <foreignObject x="114" y="19.5" width="28" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$P_\text{a}$</div></foreignObject>
  </g>
</svg>

Ratkaisu alkaa siitä, että valitset lain tilanteen mukaan.

- Kysytäänkö nopeutta tai korkeutta eri kohdissa, ja tunnetaanko voimien tekemä työ? Käytä energiaperiaatetta.
- Törmäävätkö kappaleet tai työntävätkö ne toisiaan? Käytä liikemäärän säilymistä.
- Kysytäänkö voimaa, ja tunnetaanko aika? Käytä impulssiperiaatetta.

Moni tehtävä yhdistää näitä lakeja: ensin energia, sitten törmäys ja sitten taas energia.

Nyt voimme vastata alun kysymykseen. Kun vaunut kytkeytyvät, niiden voimat toisiinsa ovat sisäisiä. Siksi liikemäärä $32\,000\,\text{kg} \cdot 1{,}6\,\text{m/s} = 51\,200\,\text{kg} \cdot \text{m/s}$ säilyy. Sama liikemäärä jakautuu nyt kaksinkertaiselle massalle, joten nopeus puolittuu: $0{,}80\,\text{m/s}$. Liike-energia $\tfrac12 mv^2$ pienenee silloin $41\,\text{kJ}$:sta $20\,\text{kJ}$:iin. Puolet liike-energiasta muuttuu puskurien ja kytkimien sisäenergiaksi ja ääneksi.

<svg data-fig="tormays" viewBox="0 0 420 560" role="img" aria-label="Kaavakuva. Nopeudet ja palkit ovat mittakaavassa. Ylhäällä on tilanne ennen törmäystä: vasen vaunu liikkuu oikealle nopeudella 1,6 m/s, ja sininen nuoli näyttää nopeuden. Oikea vaunu on levossa. Sen alla on tilanne törmäyksen jälkeen: vaunut ovat kiinni toisissaan ja liikkuvat yhdessä nopeudella 0,80 m/s. Nuoli on puolet lyhyempi. Alhaalla on palkit. Kokonaisliikemäärä on sama ennen ja jälkeen, 51 200 kilogrammametriä sekunnissa. Liike-energia on ennen 41 kJ ja jälkeen 20 kJ. Puuttuva puolikas on muuttunut puskurien ja kytkimien sisäenergiaksi." style="max-width:100%;font-size:20px">
  <foreignObject x="8" y="10" width="60" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px">$\text{ennen}$</div></foreignObject>
  <line x1="0" y1="130" x2="420" y2="130" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <rect x="20" y="60" width="110" height="46" rx="4" fill="#c8735f" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="42" cy="114" r="9" fill="#1f2933"/>
  <circle cx="108" cy="114" r="9" fill="#1f2933"/>
  <rect x="290" y="60" width="110" height="46" rx="4" fill="#c8735f" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="312" cy="114" r="9" fill="#1f2933"/>
  <circle cx="378" cy="114" r="9" fill="#1f2933"/>
  <line x1="75" y1="44" x2="222" y2="44" stroke="#1971c2" stroke-width="4" stroke-linecap="butt"/>
  <path d="M235,44 L221,50.5 L221,37.5 Z" fill="#1971c2" stroke-linejoin="round"/>
  <foreignObject x="119.5" y="8" width="81" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#1971c2">$1{,}6\,\text{m/s}$</div></foreignObject>
  <foreignObject x="327" y="29" width="36" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:18px">$v = 0$</div></foreignObject>
  <foreignObject x="8" y="148" width="81" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px">$\text{jälkeen}$</div></foreignObject>
  <line x1="0" y1="260" x2="420" y2="260" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <rect x="100" y="190" width="110" height="46" rx="4" fill="#c8735f" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="122" cy="244" r="9" fill="#1f2933"/>
  <circle cx="188" cy="244" r="9" fill="#1f2933"/>
  <rect x="214" y="190" width="110" height="46" rx="4" fill="#c8735f" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="236" cy="244" r="9" fill="#1f2933"/>
  <circle cx="302" cy="244" r="9" fill="#1f2933"/>
  <rect x="208" y="206" width="8" height="10" fill="#1f2933"/>
  <line x1="155" y1="176" x2="222" y2="176" stroke="#1971c2" stroke-width="4" stroke-linecap="butt"/>
  <path d="M235,176 L221,182.5 L221,169.5 Z" fill="#1971c2" stroke-linejoin="round"/>
  <foreignObject x="290" y="152" width="91" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px;color:#1971c2">$0{,}80\,\text{m/s}$</div></foreignObject>
  <line x1="10" y1="500" x2="410" y2="500" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <rect x="40" y="340" width="52" height="160" fill="#6c757d" stroke="#1f2933" stroke-width="2"/>
  <rect x="110" y="340" width="52" height="160" fill="#6c757d" stroke="#1f2933" stroke-width="2"/>
  <rect x="230" y="340" width="52" height="160" fill="#d9b26a" stroke="#1f2933" stroke-width="2"/>
  <rect x="300" y="420" width="52" height="80" fill="#d9b26a" stroke="#1f2933" stroke-width="2"/>
  <rect x="300" y="340" width="52" height="80" fill="#dee2e6" stroke="#1f2933" stroke-width="1.5" stroke-dasharray="6 4"/>
  <foreignObject x="76" y="280" width="50" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$p_\text{kok}$</div></foreignObject>
  <foreignObject x="241.5" y="280" width="29" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$E_\text{k}$</div></foreignObject>
  <foreignObject x="40" y="512" width="52" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$\text{ennen}$</div></foreignObject>
  <foreignObject x="101" y="512" width="70" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$\text{jälkeen}$</div></foreignObject>
  <foreignObject x="230" y="512" width="52" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$\text{ennen}$</div></foreignObject>
  <foreignObject x="291" y="512" width="70" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$\text{jälkeen}$</div></foreignObject>
  <foreignObject x="260" y="312" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#6b7480">$\text{sisäenergiaksi}$</div></foreignObject>
  <foreignObject x="39.5" y="308" width="123" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$51\,200\,\text{kg} \cdot \text{m/s}$</div></foreignObject>
  <foreignObject x="230" y="410" width="52" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$41\,\text{kJ}$</div></foreignObject>
  <foreignObject x="300" y="450" width="52" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$20\,\text{kJ}$</div></foreignObject>
</svg>

## Kaava: Mekaaninen energia ja liikemäärä

### Energia

```kaavat
liike-energia :: E_\text{k} = \tfrac{1}{2}\,mv^2
painovoimaan liittyvä potentiaalienergia maanpinnalla :: E_\text{p} = mgh
```

Kaavoissa $m$ on massa ($\text{kg}$), $v$ nopeus ($\text{m/s}$) ja $g = 9{,}81\,\text{m/s}^2$. $h$ on korkeus nollatasosta ($\text{m}$). Nollataso on korkeus, jonka itse valitset korkeuden nollakohdaksi. $E_\text{p} = mgh$ pätee Maan pinnan lähellä. Energiaperiaate on

```kaavat
mekaniikan energiaperiaate :: E_{\text{p}0} + E_{\text{k}0} + W = E_\text{p} + E_\text{k}
```

Kaavassa indeksi $0$ tarkoittaa alkutilaa. $W$ on muiden voimien kuin painon tekemä työ ($\text{J}$). Vakiovoiman työ on $W = F_\parallel\,s$. Siinä $F_\parallel$ on voiman komponentti eli osa, joka on liikkeen suuntainen. Kitkan ja ilmanvastuksen työ on negatiivinen. Kun $W = 0$, mekaaninen energia säilyy: $E_{\text{p}0} + E_{\text{k}0} = E_\text{p} + E_\text{k}$.

```pysahdy
Mikä on kitkan tekemän työn etumerkki energiaperiaatteessa? Miksi?
---
Kitkan työ on negatiivinen, $W < 0$. Kitkavoima on liikkeen suuntaa vastaan. Siksi se pienentää mekaanista energiaa. Energia muuttuu sisäenergiaksi.
```

### Liikemäärä ja impulssi

```kaavat
liikemäärä :: \overline{p} = m\overline{v}
voiman impulssi :: \overline{I} = \overline{F}\Delta t
impulssi-liikemääräperiaate :: \overline{I} = \Delta\overline{p}
```

Kaavoissa $\overline{p}$ on liikemäärä ($\text{kg} \cdot \text{m/s}$) ja $\overline{I}$ impulssi ($\text{N} \cdot \text{s}$). $\overline{F}$ on voima, joka on vakiosuuruinen aikavälin $\Delta t$ ajan. Liikemäärä muuttuu kokonaisvoiman impulssin verran: $\Sigma\overline{F}\,\Delta t = \Delta\overline{p}$. Jos voima muuttuu, keskimääräinen voima on $F_\text{ka} = |\Delta p| : \Delta t$. Yhdessä ulottuvuudessa eli suoralla viivalla valitaan positiivinen suunta. Nopeudet, jotka osoittavat vastakkaiseen suuntaan, ovat negatiivisia. Kun ulkoisten voimien impulssi on niin pieni, ettei sillä ole merkitystä,

```latex
m_1 v_1 + m_2 v_2 = m_1 v_1' + m_2 v_2'
```

Kimmoisassa törmäyksessä myös liike-energia säilyy. Täysin kimmottomassa törmäyksessä kappaleet jatkavat yhteisellä nopeudella, $v_1' = v_2' = v'$. Silloin liike-energiaa muuttuu sisäenergiaksi eniten.

```pysahdy
Kaksi kappaletta törmää kimmottomasti ja jatkaa yhdessä. Mikä säilyy ja mikä ei?
---
Liikemäärä säilyy, koska ulkoisten voimien impulssi on hyvin pieni. Liike-energiaa muuttuu sisäenergiaksi. Siksi liike-energia ei säily.
```

### Sovellukset

Auton pysähtymismatka $s_\text{p}$ ($\text{m}$) vaakasuoralla tiellä on reaktiomatka ja jarrutusmatka yhteensä. Reaktioajan $t_\text{r}$ ($\text{s}$) auto kulkee vakionopeudella $v_0$ ($\text{m/s}$). Jarrutuksessa nopeus pienenee nollaan, ja hidastuvuus $a$ ($\text{m/s}^2$) on vakio. Kun renkaat ovat juuri lukkiutumassa, $a = \mu g$.

<svg data-fig="pysahtyminen" viewBox="0 0 600 360" role="img" aria-label="Kaavakuva, ei lukuarvoja. Kuvassa on auton nopeus v ajan t funktiona. Reaktioajan t r nopeus pysyy lähtönopeutena v 0. Silloin kuvaaja on vaakasuora. Sen alla on sininen suorakulmio, reaktiomatka s r. Sitten tulee jarrutus, jonka aika on t j. Nopeus pienenee tasaisesti nollaan. Silloin kuvaaja on laskeva suora. Sen alla on hiekanvärinen kolmio, jarrutusmatka s j. Auto pysähtyy hetkellä t r + t j." style="max-width:100%;font-size:24px">
  <line x1="89" y1="300" x2="484" y2="300" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M496,300 L483,306 L483,294 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="90" y1="301" x2="90" y2="56" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M90,44 L96,57 L84,57 Z" fill="#1f2933" stroke-linejoin="round"/>
  <foreignObject x="60" y="305.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$0$</div></foreignObject>
  <foreignObject x="502" y="285.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$t$</div></foreignObject>
  <foreignObject x="80" y="13.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$v$</div></foreignObject>
  <polygon points="90,300 90,127.5 185,127.5 185,300" fill="#d0e6fb" fill-opacity="0.9"/>
  <polygon points="185,300 185,127.5 394,300" fill="#f1dfb5" fill-opacity="0.9"/>
  <polyline points="185,300 185,127.5" fill="none" stroke="#6b7480" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 5"/>
  <polyline points="90,127.5 185,127.5 394,300" fill="none" stroke="#1f2933" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/>
  <foreignObject x="45" y="113" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$v_0$</div></foreignObject>
  <foreignObject x="168.5" y="311.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$t_\text{r}$</div></foreignObject>
  <foreignObject x="359" y="311.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$t_\text{r} + t_\text{j}$</div></foreignObject>
  <foreignObject x="121" y="199" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#1971c2">$s_\text{r}$</div></foreignObject>
  <foreignObject x="238" y="228" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$s_\text{j}$</div></foreignObject>
  <foreignObject x="97" y="93.5" width="81" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#6b7480">$\text{reaktio}$</div></foreignObject>
  <foreignObject x="306.5" y="161.5" width="91" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px;color:#6b7480">$\text{jarrutus}$</div></foreignObject>
</svg>

```johda
Auton nopeus on $v_0$, kun kuljettaja huomaa esteen. Reaktioaika on $t_\text{r}$, ja jarrutuksen hidastuvuus $a$ on vakio. Johda pysähtymismatka $s_\text{p}$.
---
Reaktioajan auto liikkuu tasaisella nopeudella. Käytä kaavaa paikka tasaisesti kiihtyvässä suoraviivaisessa liikkeessä. Kiihtyvyys on nolla, joten reaktiomatka on

$$s_\text{r} = v_0\,t_\text{r}$$

Jarrutuksessa kiihtyvyys on $-a$. Loppunopeus on nolla. Kaava nopeus tasaisesti kiihtyvässä liikkeessä antaa jarrutusajan $t_\text{j}$:

$$0 = v_0 - a\,t_\text{j} \quad\Rightarrow\quad t_\text{j} = \frac{v_0}{a}$$

Sijoita jarrutusaika paikan lausekkeeseen. Jarrutusmatka on

$$s_\text{j} = v_0\,t_\text{j} - \tfrac12\,a\,t_\text{j}^2 = \frac{v_0^2}{a} - \frac{v_0^2}{2a} = \frac{v_0^2}{2a}$$

Pysähtymismatka on reaktiomatka ja jarrutusmatka yhteensä:

$$s_\text{p} = s_\text{r} + s_\text{j} = v_0\,t_\text{r} + \frac{v_0^2}{2a}$$

Saman jarrutusmatkan saa myös energiaperiaatteesta. Newtonin 2. lain mukaan jarruttava kokonaisvoima on $ma$. Sen työ on $-ma\,s_\text{j}$, ja se vie koko liike-energian $\tfrac12 mv_0^2$. Kuvaajassa matkat ovat pinta-aloja. Reaktiomatka on suorakulmio. Jarrutusmatka on kolmio, jonka ala on $\tfrac12\,v_0 t_\text{j}$.
```

Vesivoimalassa vesi putoaa ja menettää potentiaalienergiaa. Osa tästä energiasta muuttuu sähköksi. Hyötysuhde $\eta$ kertoo, kuinka suuri osa. Vesivoimalan sähköteho on $P_\text{vesi}$ ($\text{W}$). Veden tiheys on $\rho$ ($\text{kg/m}^3$). Virtaama $Q$ ($\text{m}^3\text{/s}$) on vesimäärä sekunnissa. Putouskorkeus on $h$ ($\text{m}$).

```johda
Vesivoimalan läpi virtaa vettä virtaamalla $Q$. Putouskorkeus on $h$, ja hyötysuhde on $\eta$. Johda voimalan sähköteho $P_\text{vesi}$.
---
Ajassa $\Delta t$ voimalan läpi virtaa vettä tilavuus $V = Q\,\Delta t$. Tiheys on $\rho = \tfrac{m}{V}$. Siksi veden massa on

$$m = \rho V = \rho Q\,\Delta t$$

Vesi putoaa korkeuden $h$. Sen painovoimaan liittyvä potentiaalienergia pienenee määrän

$$\Delta E = mgh = \rho Q\,\Delta t\,gh$$

Veden nopeus on putouksen alussa ja lopussa melkein sama. Siksi tämä energia tulee voimalalle. Teho on energian muutos aikayksikköä kohden. Vesi tuo siis voimalaan tehon

$$P_\text{o} = \frac{\Delta E}{\Delta t} = \rho Qgh$$

Hyötysuhde on $\eta = \tfrac{P_\text{a}}{P_\text{o}}$. Se kertoo, mikä osa tehosta saadaan sähkönä:

$$P_\text{vesi} = \eta P_\text{o} = \eta\rho Qgh$$
```

Tuulivoimalassa ilma tuo roottorin läpi liike-energiaa. Osa siitä muuttuu sähköksi. Tuulivoimalan sähköteho on $P_\text{tuuli}$ ($\text{W}$). Ilman tiheys on $\rho$. Ilma virtaa nopeudella $v$ ($\text{m/s}$) kohtisuoraan roottorin läpi. Roottori pyyhkäisee pinta-alan $A$ ($\text{m}^2$).

<svg data-fig="tuuli" viewBox="0 0 600 420" role="img" aria-label="Kaavakuva sivulta, ei lukuarvoja. Oikealla on tuulivoimala: torni, konehuone ja kolme lapaa. Roottori pyyhkäisee pinta-alan A. Se on piirretty soikiona. Tuuli puhaltaa vasemmalta nopeudella v. Tuulta kuvaavat siniset nuolet. Roottorin vasemmalla puolella on vaaleansininen ilmalieriö. Sen pohja on ala A ja pituus v kertaa delta t. Se on ilma, joka kulkee roottorin läpi ajassa delta t." style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-sailymislait-tuuli.webp" x="1.2" y="0" width="597" height="422.9" preserveAspectRatio="none"/>
  <foreignObject x="235" y="93.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#1971c2">$v$</div></foreignObject>
  <foreignObject x="458" y="73.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$A$</div></foreignObject>
  <foreignObject x="256" y="335.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$v\,\Delta t$</div></foreignObject>
  <foreignObject x="146" y="44" width="143" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px;color:#6b7480">$\text{ilmaa ajassa } \Delta t$</div></foreignObject>
</svg>

```johda
Tuuli puhaltaa nopeudella $v$ kohtisuoraan roottoria vastaan. Roottorin pyyhkäisemä pinta-ala on $A$, ja hyötysuhde on $\eta$. Johda tuulivoimalan sähköteho $P_\text{tuuli}$.
---
Ajassa $\Delta t$ ilma kulkee matkan $v\,\Delta t$. Roottorin läpi kulkee siis ilmalieriö. Sen pohjan ala on $A$ ja pituus $v\,\Delta t$ (kuva). Tiheyden avulla lieriön massa on

$$m = \rho V = \rho A v\,\Delta t$$

Ilmalieriön liike-energia on

$$E_\text{k} = \tfrac12\,mv^2 = \tfrac12\,\rho A v\,\Delta t \cdot v^2$$

Sievennä:

$$E_\text{k} = \tfrac12\,\rho A v^3\,\Delta t$$

Teho on energia aikayksikköä kohden. Ilma tuo siis roottorille tehon

$$P_\text{o} = \frac{E_\text{k}}{\Delta t} = \tfrac12\,\rho A v^3$$

Hyötysuhde on $\eta = \tfrac{P_\text{a}}{P_\text{o}}$. Siksi sähköteho on

$$P_\text{tuuli} = \eta P_\text{o} = \tfrac12\,\eta\rho A v^3$$

Nopeus on kolmannessa potenssissa. Nopeampi tuuli tuo roottorin läpi enemmän ilmaa. Lisäksi jokaisella ilmakilogrammalla on enemmän energiaa. Tulos olettaa, että hyötysuhde pysyy vakiona. Se pätee, kun voimalan teho on pienempi kuin sen nimellisteho eli suurin teho, jolle se on tehty.
```

## Yleisiä virheitä {Virheet}

- **Liike-energia ja liikemäärä menevät sekaisin.** Törmäyksessä liikemäärä säilyy. Liike-energia säilyy vain kimmoisassa törmäyksessä. Liikemäärä ei muutu sisäenergiaksi: sisäenergiaksi muuttuu liike-energiaa.
- **Etumerkit unohtuvat.** Pallo, joka kimpoaa takaisin, muuttaa liikemääräänsä enemmän kuin pallo, joka pysähtyy. Jos pallo kimpoaa samalla nopeudella, $\Delta p = -mv - mv = -2mv$.
- **Kitka unohtuu energiaperiaatteesta.** Kitkan työ on negatiivinen. Kitka muuttaa mekaanista energiaa sisäenergiaksi. Se ei synnytä eikä hävitä energiaa.
- **Kilometrit tunnissa sijoitetaan suoraan.** Muunna ensin: $72\,\text{km/h} = 72 \cdot \tfrac{1000\,\text{m}}{3600\,\text{s}} = 20\,\text{m/s}$. Korota nopeus toiseen vasta sen jälkeen.
- **Nopeuden neliö unohtuu.** Kun nopeus on kaksinkertainen, liike-energia ja jarrutusmatka ovat nelinkertaiset. Tuulen teho on silloin kahdeksankertainen.
- **Liikemäärän säilymistä käytetään ilman ehtoa.** Kerro, miksi ulkoiset voimat eivät muuta liikemäärää törmäyksen aikana.

## Kertaa tarvittaessa {Kertaa}

- Energialajit ja nollataso: [*Liike-energia, potentiaalienergia ja mekaaninen energia*](fy4-7.html). Työ ja energiaperiaate: [*Mekaanisen energian säilyminen ja energiaperiaate*](fy4-8.html).
- Voimalat: [*Vesi- ja tuulivoima energian muuntajina*](fy4-15.html).
- Liikemäärä, impulssi ja keskimääräinen voima: [*Liikemäärä ja impulssi*](fy4-9.html). Törmäykset: [*Liikemäärän säilyminen ja yksiulotteiset törmäykset*](fy4-10.html).
- Pysähtymismatka ja turvavarusteet: [*Liikenneturvallisuus: jarrutus, turvavyö ja turvatyyny*](fy4-11.html).
