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

<svg data-fig="kartta" viewBox="0 0 344 706" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Katso ensin tehtävän tunnusmerkki. Jokaisen tunnusmerkin alla on tilannekuva. Ei kitkaa, vain painovoima: mekaaninen energia säilyy, eli alun potentiaali- ja liike-energian summa on yhtä suuri kuin lopun. Kuvassa pallo on radan korkeimmassa kohdassa korkeudella h ja radan alapäässä, jossa sen nopeus on suuri. Kitka tai moottori tekee työtä: energiaperiaate, jossa alun mekaaniseen energiaan lisätään muiden voimien työ. Kuvassa laatikkoa vedetään oikealle voimalla F matka s ja kitka F mu vaikuttaa vasemmalle. Kappale liikkuu: liike-energia on puolet m v toiseen. Kuvassa on massan m laatikko, joka liikkuu nopeudella v oikealle. Korkeus muuttuu: potentiaalienergia on m g h. Kuvassa massan m laatikko on korkeudella h ja siihen vaikuttaa paino G alas. Törmäys tai räjähdys: liikemäärä säilyy, ennen on yhtä suuri kuin jälkeen. Kuvassa kaksi vaunua, massat m yksi ja m kaksi, liikkuvat toisiaan kohti nopeuksilla v yksi ja v kaksi. Kimmoisa törmäys: myös liike-energia säilyy, sen muutos on nolla. Kuvassa kaksi kimmoisaa palloa kimpoaa törmäyksen jälkeen erilleen nopeuksilla v yksi ja v kaksi. Voima vaikuttaa tietyn ajan: impulssi on liikemäärän muutos. Kuvassa pallo osuu seinään nopeudella v ja palaa takaisin nopeudella v pilkku, ja seinä vaikuttaa palloon voimalla F. Teho tai hyötysuhde kysytään: hyötysuhde on antoteho jaettuna ottoteholla. Kuvassa leveä nuoli, ottoteho P o, jakautuu kapeaksi antotehon nuoleksi P a ja harmaaksi hukkatehon nuoleksi." class="fig-rows1" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="336" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="4" y="27" width="336" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{ensin tunnusmerkki, sitten laki}$</div></foreignObject>
  <path d="M4,51.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,62)">
  <path d="M6,12 C16,44 30,54 56,54" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M6,8 H48" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="8" cy="8" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="32" cy="50" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M36,42 L52,42" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M47.2,39.4 L52,42 L47.2,44.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33" y="26.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M60,8 V54 M57,8 h6 M57,54 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="15.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$h$</div></foreignObject>
  </g>
  <foreignObject x="78" y="56" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{ei kitkaa, vain painovoima}$</div></foreignObject>
  <foreignObject x="78" y="81" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{mekaaninen energia säilyy}$</div></foreignObject>
  <rect x="78" y="106" width="230" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="107.5" width="222" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\small E_{\text{p}0} + E_{\text{k}0} = E_\text{p} + E_\text{k}$</div></foreignObject>
  <path d="M4,135.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,146)">
  <path d="M3,44 H61" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="14" y="28" width="16" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M30,34 L48,34" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M43.2,31.4 L48,34 L43.2,36.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="34" y="16.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M14,39 L3,39" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M7.8,41.6 L3,39 L7.8,36.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="-1.5" y="21.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\mu}$</div></foreignObject>
  <path d="M14,58 H56 M14,54 v8 M56,54 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33" y="44.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$s$</div></foreignObject>
  </g>
  <foreignObject x="78" y="140" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kitka tai moottori tekee työtä}$</div></foreignObject>
  <foreignObject x="78" y="165" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{energiaperiaate}$</div></foreignObject>
  <rect x="78" y="190" width="256" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="191.5" width="248" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\small E_{\text{p}0} + E_{\text{k}0} + W = E_\text{p} + E_\text{k}$</div></foreignObject>
  <path d="M4,219.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,232)">
  <path d="M4,48 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="8" y="30" width="24" height="18" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="14" y="32" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M36,38 L58,38" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M53.2,35.4 L58,38 L53.2,40.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="40" y="21.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="224" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kappale liikkuu}$</div></foreignObject>
  <foreignObject x="78" y="249" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{liike-energia}$</div></foreignObject>
  <rect x="78" y="274" width="124" height="28" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="277" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E_\text{k} = \tfrac12 mv^2$</div></foreignObject>
  <path d="M4,307.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,318)">
  <path d="M4,60 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="12" y="18" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="17" y="19" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M28,34 L28,56" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M30.6,51.2 L28,56 L25.4,51.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="10" y="41.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}$</div></foreignObject>
  <path d="M34,18 H52" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M55,18 V60 M52,18 h6 M52,60 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="42" y="31.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$h$</div></foreignObject>
  </g>
  <foreignObject x="78" y="312" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{korkeus muuttuu}$</div></foreignObject>
  <foreignObject x="78" y="337" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{potentiaalienergia}$</div></foreignObject>
  <rect x="78" y="362" width="106" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="363.5" width="98" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E_\text{p} = mgh$</div></foreignObject>
  <path d="M4,391.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,402)">
  <path d="M3,50 H61" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="5" y="32" width="20" height="18" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="38" y="30" width="20" height="20" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="8" y="34.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$m_1$</div></foreignObject>
  <foreignObject x="41" y="33.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$m_2$</div></foreignObject>
  <path d="M6,22 L26,22" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M21.2,19.4 L26,22 L21.2,24.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="4" y="3.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}_1$</div></foreignObject>
  <path d="M58,22 L38,22" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M42.8,24.6 L38,22 L42.8,19.4" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="44" y="3.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="396" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{törmäys tai räjähdys}$</div></foreignObject>
  <foreignObject x="78" y="421" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{liikemäärä säilyy}$</div></foreignObject>
  <rect x="78" y="446" width="210" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="447.5" width="202" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\overline{p}_\text{ennen} = \overline{p}_\text{jälkeen}$</div></foreignObject>
  <path d="M4,475.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,486)">
  <circle cx="26" cy="34" r="8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="42" cy="34" r="8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M16,34 L3,34" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M7.8,36.6 L3,34 L7.8,31.4" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="2" y="13.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}_1$</div></foreignObject>
  <path d="M52,34 L62,34" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,31.4 L62,34 L57.2,36.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46" y="13.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="480" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kimmoisa törmäys}$</div></foreignObject>
  <foreignObject x="78" y="505" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{liike-energia säilyy}$</div></foreignObject>
  <rect x="78" y="530" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="531.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Delta E_\text{k} = 0$</div></foreignObject>
  <path d="M4,559.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,564)">
  <rect x="41" y="6" width="6" height="52" rx="1" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="33.5" cy="33" r="6" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M3,18 L27,18" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M22.2,15.4 L27,18 L22.2,20.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="8" y="1.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M27,50 L3,50" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M7.8,52.6 L3,50 L7.8,47.4" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="8" y="52.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}'$</div></foreignObject>
  <path d="M61,33 L41,33" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M45.8,35.6 L41,33 L45.8,30.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="49" y="15.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="572" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{voima vaikuttaa tietyn ajan}$</div></foreignObject>
  <foreignObject x="78" y="597" width="105" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{impulssi}$</div></foreignObject>
  <rect x="191" y="595" width="116" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="195" y="596.5" width="108" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\overline{I} = \Delta\overline{p}$</div></foreignObject>
  <path d="M4,631.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,636)">
  <rect x="2" y="24" width="22" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="4" y="25.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$P_\text{o}$</div></foreignObject>
  <path d="M24,25 H46 V19 L60,29 L46,39 V33 H24 Z" fill="#d76a10" stroke-linejoin="round"/>
  <foreignObject x="33" y="3.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$P_\text{a}$</div></foreignObject>
  <path d="M24,42 L50,56" fill="none" stroke="#7d9a86" stroke-width="4.5" stroke-linecap="round"/>
  <path d="M46.2,50.1 L50,56 L43.0,56.0" fill="none" stroke="#7d9a86" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <foreignObject x="78" y="644" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{teho tai hyötysuhde kysytään}$</div></foreignObject>
  <foreignObject x="78" y="669" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{hyötysuhde}$</div></foreignObject>
  <rect x="210" y="667" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="214" y="668.5" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = P_\text{a}/P_\text{o}$</div></foreignObject>
  <path d="M4,703.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-2" viewBox="0 0 702 360" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Katso ensin tehtävän tunnusmerkki. Jokaisen tunnusmerkin alla on tilannekuva. Ei kitkaa, vain painovoima: mekaaninen energia säilyy, eli alun potentiaali- ja liike-energian summa on yhtä suuri kuin lopun. Kuvassa pallo on radan korkeimmassa kohdassa korkeudella h ja radan alapäässä, jossa sen nopeus on suuri. Kitka tai moottori tekee työtä: energiaperiaate, jossa alun mekaaniseen energiaan lisätään muiden voimien työ. Kuvassa laatikkoa vedetään oikealle voimalla F matka s ja kitka F mu vaikuttaa vasemmalle. Kappale liikkuu: liike-energia on puolet m v toiseen. Kuvassa on massan m laatikko, joka liikkuu nopeudella v oikealle. Korkeus muuttuu: potentiaalienergia on m g h. Kuvassa massan m laatikko on korkeudella h ja siihen vaikuttaa paino G alas. Törmäys tai räjähdys: liikemäärä säilyy, ennen on yhtä suuri kuin jälkeen. Kuvassa kaksi vaunua, massat m yksi ja m kaksi, liikkuvat toisiaan kohti nopeuksilla v yksi ja v kaksi. Kimmoisa törmäys: myös liike-energia säilyy, sen muutos on nolla. Kuvassa kaksi kimmoisaa palloa kimpoaa törmäyksen jälkeen erilleen nopeuksilla v yksi ja v kaksi. Voima vaikuttaa tietyn ajan: impulssi on liikemäärän muutos. Kuvassa pallo osuu seinään nopeudella v ja palaa takaisin nopeudella v pilkku, ja seinä vaikuttaa palloon voimalla F. Teho tai hyötysuhde kysytään: hyötysuhde on antoteho jaettuna ottoteholla. Kuvassa leveä nuoli, ottoteho P o, jakautuu kapeaksi antotehon nuoleksi P a ja harmaaksi hukkatehon nuoleksi." class="fig-rows2" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="223" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="233" y="4" width="465" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{ensin tunnusmerkki, sitten laki}$</div></foreignObject>
  <path d="M4,29.5 h694" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,40)">
  <path d="M6,12 C16,44 30,54 56,54" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M6,8 H48" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="8" cy="8" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="32" cy="50" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M36,42 L52,42" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M47.2,39.4 L52,42 L47.2,44.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33" y="26.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M60,8 V54 M57,8 h6 M57,54 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="15.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$h$</div></foreignObject>
  </g>
  <foreignObject x="78" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{ei kitkaa, vain painovoima}$</div></foreignObject>
  <foreignObject x="78" y="59" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{mekaaninen energia säilyy}$</div></foreignObject>
  <rect x="78" y="84" width="230" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="85.5" width="222" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\small E_{\text{p}0} + E_{\text{k}0} = E_\text{p} + E_\text{k}$</div></foreignObject>
  <path d="M4,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,40)">
  <path d="M3,44 H61" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="14" y="28" width="16" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M30,34 L48,34" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M43.2,31.4 L48,34 L43.2,36.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="34" y="16.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M14,39 L3,39" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M7.8,41.6 L3,39 L7.8,36.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="-1.5" y="21.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\mu}$</div></foreignObject>
  <path d="M14,58 H56 M14,54 v8 M56,54 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33" y="44.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$s$</div></foreignObject>
  </g>
  <foreignObject x="436" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kitka tai moottori tekee työtä}$</div></foreignObject>
  <foreignObject x="436" y="59" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{energiaperiaate}$</div></foreignObject>
  <rect x="436" y="84" width="256" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="85.5" width="248" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\small E_{\text{p}0} + E_{\text{k}0} + W = E_\text{p} + E_\text{k}$</div></foreignObject>
  <path d="M362,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,126)">
  <path d="M4,48 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="8" y="30" width="24" height="18" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="14" y="32" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M36,38 L58,38" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M53.2,35.4 L58,38 L53.2,40.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="40" y="21.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kappale liikkuu}$</div></foreignObject>
  <foreignObject x="78" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{liike-energia}$</div></foreignObject>
  <rect x="78" y="168" width="124" height="28" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="171" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E_\text{k} = \tfrac12 mv^2$</div></foreignObject>
  <path d="M4,201.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,126)">
  <path d="M4,60 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="12" y="18" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="17" y="19" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M28,34 L28,56" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M30.6,51.2 L28,56 L25.4,51.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="10" y="41.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}$</div></foreignObject>
  <path d="M34,18 H52" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M55,18 V60 M52,18 h6 M52,60 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="42" y="31.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$h$</div></foreignObject>
  </g>
  <foreignObject x="436" y="120" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{korkeus muuttuu}$</div></foreignObject>
  <foreignObject x="436" y="145" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{potentiaalienergia}$</div></foreignObject>
  <rect x="436" y="170" width="106" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="171.5" width="98" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E_\text{p} = mgh$</div></foreignObject>
  <path d="M362,201.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,212)">
  <path d="M3,50 H61" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="5" y="32" width="20" height="18" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="38" y="30" width="20" height="20" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="8" y="34.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$m_1$</div></foreignObject>
  <foreignObject x="41" y="33.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$m_2$</div></foreignObject>
  <path d="M6,22 L26,22" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M21.2,19.4 L26,22 L21.2,24.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="4" y="3.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}_1$</div></foreignObject>
  <path d="M58,22 L38,22" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M42.8,24.6 L38,22 L42.8,19.4" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="44" y="3.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="206" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{törmäys tai räjähdys}$</div></foreignObject>
  <foreignObject x="78" y="231" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{liikemäärä säilyy}$</div></foreignObject>
  <rect x="78" y="256" width="210" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="257.5" width="202" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\overline{p}_\text{ennen} = \overline{p}_\text{jälkeen}$</div></foreignObject>
  <path d="M4,285.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,212)">
  <circle cx="26" cy="34" r="8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="42" cy="34" r="8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M16,34 L3,34" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M7.8,36.6 L3,34 L7.8,31.4" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="2" y="13.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}_1$</div></foreignObject>
  <path d="M52,34 L62,34" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,31.4 L62,34 L57.2,36.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46" y="13.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}_2$</div></foreignObject>
  </g>
  <foreignObject x="436" y="206" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kimmoisa törmäys}$</div></foreignObject>
  <foreignObject x="436" y="231" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{liike-energia säilyy}$</div></foreignObject>
  <rect x="436" y="256" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="257.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Delta E_\text{k} = 0$</div></foreignObject>
  <path d="M362,285.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,290)">
  <rect x="41" y="6" width="6" height="52" rx="1" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="33.5" cy="33" r="6" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M3,18 L27,18" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M22.2,15.4 L27,18 L22.2,20.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="8" y="1.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M27,50 L3,50" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M7.8,52.6 L3,50 L7.8,47.4" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="8" y="52.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}'$</div></foreignObject>
  <path d="M61,33 L41,33" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M45.8,35.6 L41,33 L45.8,30.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="49" y="15.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="298" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{voima vaikuttaa tietyn ajan}$</div></foreignObject>
  <foreignObject x="78" y="323" width="105" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{impulssi}$</div></foreignObject>
  <rect x="191" y="321" width="116" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="195" y="322.5" width="108" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\overline{I} = \Delta\overline{p}$</div></foreignObject>
  <path d="M4,357.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,290)">
  <rect x="2" y="24" width="22" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="4" y="25.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$P_\text{o}$</div></foreignObject>
  <path d="M24,25 H46 V19 L60,29 L46,39 V33 H24 Z" fill="#d76a10" stroke-linejoin="round"/>
  <foreignObject x="33" y="3.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$P_\text{a}$</div></foreignObject>
  <path d="M24,42 L50,56" fill="none" stroke="#7d9a86" stroke-width="4.5" stroke-linecap="round"/>
  <path d="M46.2,50.1 L50,56 L43.0,56.0" fill="none" stroke="#7d9a86" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <foreignObject x="436" y="298" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{teho tai hyötysuhde kysytään}$</div></foreignObject>
  <foreignObject x="436" y="323" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{hyötysuhde}$</div></foreignObject>
  <rect x="568" y="321" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="572" y="322.5" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = P_\text{a}/P_\text{o}$</div></foreignObject>
  <path d="M362,357.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-3" viewBox="0 0 1060 276" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Katso ensin tehtävän tunnusmerkki. Jokaisen tunnusmerkin alla on tilannekuva. Ei kitkaa, vain painovoima: mekaaninen energia säilyy, eli alun potentiaali- ja liike-energian summa on yhtä suuri kuin lopun. Kuvassa pallo on radan korkeimmassa kohdassa korkeudella h ja radan alapäässä, jossa sen nopeus on suuri. Kitka tai moottori tekee työtä: energiaperiaate, jossa alun mekaaniseen energiaan lisätään muiden voimien työ. Kuvassa laatikkoa vedetään oikealle voimalla F matka s ja kitka F mu vaikuttaa vasemmalle. Kappale liikkuu: liike-energia on puolet m v toiseen. Kuvassa on massan m laatikko, joka liikkuu nopeudella v oikealle. Korkeus muuttuu: potentiaalienergia on m g h. Kuvassa massan m laatikko on korkeudella h ja siihen vaikuttaa paino G alas. Törmäys tai räjähdys: liikemäärä säilyy, ennen on yhtä suuri kuin jälkeen. Kuvassa kaksi vaunua, massat m yksi ja m kaksi, liikkuvat toisiaan kohti nopeuksilla v yksi ja v kaksi. Kimmoisa törmäys: myös liike-energia säilyy, sen muutos on nolla. Kuvassa kaksi kimmoisaa palloa kimpoaa törmäyksen jälkeen erilleen nopeuksilla v yksi ja v kaksi. Voima vaikuttaa tietyn ajan: impulssi on liikemäärän muutos. Kuvassa pallo osuu seinään nopeudella v ja palaa takaisin nopeudella v pilkku, ja seinä vaikuttaa palloon voimalla F. Teho tai hyötysuhde kysytään: hyötysuhde on antoteho jaettuna ottoteholla. Kuvassa leveä nuoli, ottoteho P o, jakautuu kapeaksi antotehon nuoleksi P a ja harmaaksi hukkatehon nuoleksi." class="fig-rows3" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="223" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="233" y="4" width="823" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{ensin tunnusmerkki, sitten laki}$</div></foreignObject>
  <path d="M4,29.5 h1052" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,42)">
  <path d="M6,12 C16,44 30,54 56,54" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M6,8 H48" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="8" cy="8" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="32" cy="50" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M36,42 L52,42" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M47.2,39.4 L52,42 L47.2,44.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33" y="26.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M60,8 V54 M57,8 h6 M57,54 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="15.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$h$</div></foreignObject>
  </g>
  <foreignObject x="78" y="36" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{ei kitkaa, vain painovoima}$</div></foreignObject>
  <foreignObject x="78" y="61" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{mekaaninen energia säilyy}$</div></foreignObject>
  <rect x="78" y="86" width="230" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="87.5" width="222" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\small E_{\text{p}0} + E_{\text{k}0} = E_\text{p} + E_\text{k}$</div></foreignObject>
  <path d="M4,117.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,42)">
  <path d="M3,44 H61" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="14" y="28" width="16" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M30,34 L48,34" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M43.2,31.4 L48,34 L43.2,36.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="34" y="16.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M14,39 L3,39" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M7.8,41.6 L3,39 L7.8,36.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="-1.5" y="21.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\mu}$</div></foreignObject>
  <path d="M14,58 H56 M14,54 v8 M56,54 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33" y="44.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$s$</div></foreignObject>
  </g>
  <foreignObject x="436" y="36" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kitka tai moottori tekee työtä}$</div></foreignObject>
  <foreignObject x="436" y="61" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{energiaperiaate}$</div></foreignObject>
  <rect x="436" y="86" width="256" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="87.5" width="248" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\small E_{\text{p}0} + E_{\text{k}0} + W = E_\text{p} + E_\text{k}$</div></foreignObject>
  <path d="M362,117.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,42)">
  <path d="M4,48 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="8" y="30" width="24" height="18" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="14" y="32" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M36,38 L58,38" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M53.2,35.4 L58,38 L53.2,40.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="40" y="21.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="794" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kappale liikkuu}$</div></foreignObject>
  <foreignObject x="794" y="59" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{liike-energia}$</div></foreignObject>
  <rect x="794" y="84" width="124" height="28" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="87" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E_\text{k} = \tfrac12 mv^2$</div></foreignObject>
  <path d="M720,117.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,128)">
  <path d="M4,60 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="12" y="18" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="17" y="19" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M28,34 L28,56" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M30.6,51.2 L28,56 L25.4,51.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="10" y="41.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}$</div></foreignObject>
  <path d="M34,18 H52" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M55,18 V60 M52,18 h6 M52,60 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="42" y="31.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$h$</div></foreignObject>
  </g>
  <foreignObject x="78" y="122" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{korkeus muuttuu}$</div></foreignObject>
  <foreignObject x="78" y="147" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{potentiaalienergia}$</div></foreignObject>
  <rect x="78" y="172" width="106" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="173.5" width="98" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E_\text{p} = mgh$</div></foreignObject>
  <path d="M4,201.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,128)">
  <path d="M3,50 H61" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="5" y="32" width="20" height="18" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="38" y="30" width="20" height="20" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="8" y="34.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$m_1$</div></foreignObject>
  <foreignObject x="41" y="33.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$m_2$</div></foreignObject>
  <path d="M6,22 L26,22" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M21.2,19.4 L26,22 L21.2,24.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="4" y="3.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}_1$</div></foreignObject>
  <path d="M58,22 L38,22" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M42.8,24.6 L38,22 L42.8,19.4" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="44" y="3.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}_2$</div></foreignObject>
  </g>
  <foreignObject x="436" y="122" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{törmäys tai räjähdys}$</div></foreignObject>
  <foreignObject x="436" y="147" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{liikemäärä säilyy}$</div></foreignObject>
  <rect x="436" y="172" width="210" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="173.5" width="202" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\overline{p}_\text{ennen} = \overline{p}_\text{jälkeen}$</div></foreignObject>
  <path d="M362,201.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,128)">
  <circle cx="26" cy="34" r="8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="42" cy="34" r="8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M16,34 L3,34" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M7.8,36.6 L3,34 L7.8,31.4" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="2" y="13.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}_1$</div></foreignObject>
  <path d="M52,34 L62,34" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,31.4 L62,34 L57.2,36.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46" y="13.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}_2$</div></foreignObject>
  </g>
  <foreignObject x="794" y="122" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kimmoisa törmäys}$</div></foreignObject>
  <foreignObject x="794" y="147" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{liike-energia säilyy}$</div></foreignObject>
  <rect x="794" y="172" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="173.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Delta E_\text{k} = 0$</div></foreignObject>
  <path d="M720,201.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,206)">
  <rect x="41" y="6" width="6" height="52" rx="1" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="33.5" cy="33" r="6" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M3,18 L27,18" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M22.2,15.4 L27,18 L22.2,20.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="8" y="1.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M27,50 L3,50" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M7.8,52.6 L3,50 L7.8,47.4" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="8" y="52.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}'$</div></foreignObject>
  <path d="M61,33 L41,33" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M45.8,35.6 L41,33 L45.8,30.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="49" y="15.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="214" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{voima vaikuttaa tietyn ajan}$</div></foreignObject>
  <foreignObject x="78" y="239" width="105" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{impulssi}$</div></foreignObject>
  <rect x="191" y="237" width="116" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="195" y="238.5" width="108" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\overline{I} = \Delta\overline{p}$</div></foreignObject>
  <path d="M4,273.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,206)">
  <rect x="2" y="24" width="22" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="4" y="25.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$P_\text{o}$</div></foreignObject>
  <path d="M24,25 H46 V19 L60,29 L46,39 V33 H24 Z" fill="#d76a10" stroke-linejoin="round"/>
  <foreignObject x="33" y="3.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$P_\text{a}$</div></foreignObject>
  <path d="M24,42 L50,56" fill="none" stroke="#7d9a86" stroke-width="4.5" stroke-linecap="round"/>
  <path d="M46.2,50.1 L50,56 L43.0,56.0" fill="none" stroke="#7d9a86" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <foreignObject x="436" y="214" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{teho tai hyötysuhde kysytään}$</div></foreignObject>
  <foreignObject x="436" y="239" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{hyötysuhde}$</div></foreignObject>
  <rect x="568" y="237" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="572" y="238.5" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = P_\text{a}/P_\text{o}$</div></foreignObject>
  <path d="M362,273.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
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
