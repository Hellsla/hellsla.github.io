# Liike kuvaajina

> **Miksi** raitiovaunun nopeuskuvaajasta voi päätellä pysäkkien välisen matkan, vaikka kuvaajassa ei ole yhtään metriä?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Kuvitus: kaupungin katu kesäaamuna. Kadun keskellä raitiovaunu kulkee kiskoja pitkin oikealle. Vaunun takana on viivoja, jotka näyttävät liikkeen. Vasemmalla ja oikealla on lasiset raitiovaunupysäkit. Vaunun yläpuolella on sähköjohto pylväiden välissä. Taustalla on kerrostaloja ja koivuja. Kuvassa ei ole tekstiä eikä ihmisiä." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-liike-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Ydinajatus

Liike kuvataan aina valitussa koordinaatistossa. Koordinaatistossa on suora $x$-akseli, origo eli nollakohta, positiivinen suunta ja kello. Etumerkki eli plus- tai miinusmerkki kertoo suunnan. Matka on reitin pituus, ja se ei ole koskaan negatiivinen.

**Paikka** $x$ kertoo, missä kappale on. **Siirtymä** $\Delta x$ kertoo, kuinka paljon paikka muuttuu. **Nopeus** $v$ kertoo, kuinka nopeasti ja mihin suuntaan paikka muuttuu. **Kiihtyvyys** $a$ kertoo, kuinka nopeasti nopeus muuttuu. Esimerkiksi raitiovaunu lähtee pysäkiltä, ja sen nopeus kasvaa nollasta arvoon $10\,\text{m/s}$ ajassa $10\,\text{s}$. Silloin nopeus ja kiihtyvyys ovat positiivisia. Kahden pysäkin välillä siirtymä on $450\,\text{m}$.

Saman liikkeen voi esittää kolmena kuvaajana: $(t,x)$, $(t,v)$ ja $(t,a)$. Kuvaajasta toiseen siirrytään kahdella tavalla. Kun siirrytään kuvaajasta $(t,x)$ kuvaajaan $(t,v)$ tai kuvaajasta $(t,v)$ kuvaajaan $(t,a)$, luetaan **kulmakerroin** eli kuvaajan jyrkkyys. $(t,x)$-kuvaajan kulmakerroin on nopeus, ja $(t,v)$-kuvaajan kulmakerroin on kiihtyvyys.

Kun siirrytään toiseen suuntaan, esimerkiksi kuvaajasta $(t,v)$ kuvaajaan $(t,x)$, luetaan **pinta-ala** eli kuvaajan ja aika-akselin väliin jäävä alue. Se on edellisen suureen muutos. $(t,v)$-kuvaajan pinta-ala on siirtymä.

```pysahdy
Mitä $(t,x)$-kuvaajan kulmakerroin kertoo ja mitä $(t,v)$-kuvaajan pinta-ala kertoo?
---
$(t,x)$-kuvaajan kulmakerroin on nopeus. $(t,v)$-kuvaajan pinta-ala on siirtymä.
```

<svg data-fig="kartta" viewBox="0 0 344 638" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Katso, mitä tehtävässä tiedetään tai mikä kuvaaja on annettu. Jokaisen tunnusmerkin alla on tilannekuva. Vakionopeus: paikka ajan mukaan on x on x nolla plus v t. Kuvassa auto on aika-akselilla paikassa x nolla ja myöhemmin paikassa x, ja nopeus osoittaa oikealle. Kiihtyvyys on vakio: nopeus ajan mukaan on v on v nolla plus a t. Kuvassa auto on alussa nopeudella v nolla ja myöhemmin suuremmalla nopeudella v, ja kiihtyvyys osoittaa oikealle. Kiihtyvyys on vakio ja matkaa kysytään: paikka on x nolla plus v nolla t plus puolet a t toiseen. Kuvassa auto lähtee paikasta x nolla nopeudella v nolla ja kiihtyy paikkaan x. Vakiokiihtyvyys, a ei tiedossa: keskinopeus, jolloin siirtymä on alku- ja loppunopeuden keskiarvo kertaa aika. Kuvassa on nopeuskuvaaja, jossa suora nousee arvosta v nolla arvoon v ja katkoviiva näyttää keskiarvon. Nopeus paikkakuvaajasta: kulmakerroin, v on delta x per delta t. Kuvassa on paikkakuvaajan suora ja sen kulmakertoimen kolmio, jonka sivut ovat delta t ja delta x. Kiihtyvyys nopeuskuvaajasta: kulmakerroin, a on delta v per delta t. Kuvassa on nopeuskuvaajan suora ja sen kulmakertoimen kolmio, jonka sivut ovat delta t ja delta v. Matka nopeuskuvaajasta: kuvaajan ja aika-akselin väliin jäävä pinta-ala. Kuvassa nopeuskuvaajan suoran alle jäävä alue on väritetty ja siihen on merkitty delta x." class="fig-rows1" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="336" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="4" y="27" width="336" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{kuvaaja vai kaava? katso, mitä tiedät}$</div></foreignObject>
  <path d="M4,51.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,62)">
  <path d="M2,46 L62,46" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M58.1,43.8 L62,46 L58.1,48.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13,43.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="2" y="49" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$x_0$</div></foreignObject>
  <path d="M43,43.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="36.5" y="49" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$x$</div></foreignObject>
  <rect x="4" y="34" width="18" height="8" rx="2.5" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-dasharray="2.5 2"/>
  <circle cx="8" cy="43.5" r="2.4" fill="none" stroke="#7d9a86" stroke-width="1.2"/>
  <circle cx="18" cy="43.5" r="2.4" fill="none" stroke="#7d9a86" stroke-width="1.2"/>
  <rect x="34" y="34" width="18" height="8" rx="2.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="38" cy="43.5" r="2.4" fill="#1a4b2e"/>
  <circle cx="48" cy="43.5" r="2.4" fill="#1a4b2e"/>
  <path d="M36,24 L54,24" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M49.2,21.4 L54,24 L49.2,26.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="34" y="7" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="56" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{vakionopeus}$</div></foreignObject>
  <foreignObject x="78" y="81" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{paikka ajan mukaan}$</div></foreignObject>
  <rect x="78" y="106" width="116" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="107.5" width="108" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$x = x_0 + vt$</div></foreignObject>
  <path d="M4,135.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,146)">
  <path d="M2,56 L62,56" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M58.1,53.8 L62,56 L58.1,58.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="3" y="44" width="18" height="8" rx="2.5" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-dasharray="2.5 2"/>
  <circle cx="7" cy="53.5" r="2.4" fill="none" stroke="#7d9a86" stroke-width="1.2"/>
  <circle cx="17" cy="53.5" r="2.4" fill="none" stroke="#7d9a86" stroke-width="1.2"/>
  <rect x="31" y="44" width="18" height="8" rx="2.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="35" cy="53.5" r="2.4" fill="#1a4b2e"/>
  <circle cx="45" cy="53.5" r="2.4" fill="#1a4b2e"/>
  <path d="M4,36 L16,36" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M11.2,33.4 L16,36 L11.2,38.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="-5" y="20" width="30" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}_0$</div></foreignObject>
  <path d="M32,36 L56,36" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round"/>
  <path d="M51.2,33.4 L56,36 L51.2,38.6" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="35" y="20" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M22,10 L42,10" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M37.2,7.4 L42,10 L37.2,12.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="39" y="2" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{a}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="140" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kiihtyvyys on vakio}$</div></foreignObject>
  <foreignObject x="78" y="165" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{nopeus ajan mukaan}$</div></foreignObject>
  <rect x="78" y="190" width="116" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="191.5" width="108" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$v = v_0 + at$</div></foreignObject>
  <path d="M4,219.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,232)">
  <path d="M2,46 L62,46" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M58.1,43.8 L62,46 L58.1,48.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M12,43.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="1" y="49" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$x_0$</div></foreignObject>
  <path d="M44,43.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="37.5" y="49" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$x$</div></foreignObject>
  <rect x="3" y="34" width="18" height="8" rx="2.5" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-dasharray="2.5 2"/>
  <circle cx="7" cy="43.5" r="2.4" fill="none" stroke="#7d9a86" stroke-width="1.2"/>
  <circle cx="17" cy="43.5" r="2.4" fill="none" stroke="#7d9a86" stroke-width="1.2"/>
  <rect x="35" y="34" width="18" height="8" rx="2.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="39" cy="43.5" r="2.4" fill="#1a4b2e"/>
  <circle cx="49" cy="43.5" r="2.4" fill="#1a4b2e"/>
  <path d="M4,27 L16,27" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M11.2,24.4 L16,27 L11.2,29.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="-5" y="11" width="30" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}_0$</div></foreignObject>
  <path d="M30,12 L50,12" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M45.2,9.4 L50,12 L45.2,14.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46" y="4" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{a}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="224" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kiihtyvyys on vakio, matka?}$</div></foreignObject>
  <foreignObject x="78" y="249" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{paikka ajan mukaan}$</div></foreignObject>
  <rect x="78" y="274" width="196" height="28" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="277" width="188" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$x = x_0 + v_0 t + \tfrac12 at^2$</div></foreignObject>
  <path d="M4,307.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,320)">
  <path d="M15,52 V38 L51,16 V52 Z" fill="#dfe6d5" stroke-linejoin="round"/>
  <path d="M15,52 L61,52" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M57.1,49.8 L61,52 L57.1,54.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M15,52 L15,5" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M12.8,8.9 L15,5 L17.2,8.9" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46.5" y="53" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$t$</div></foreignObject>
  <path d="M15,27 H51" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M15,38 L51,16" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="-4" y="31" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$v_0$</div></foreignObject>
  <foreignObject x="50.5" y="6" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$v$</div></foreignObject>
  <foreignObject x="18" y="33" width="30" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\tfrac{v_0+v}{2}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="312" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{vakiokiihtyvyys, a ei tiedossa}$</div></foreignObject>
  <foreignObject x="78" y="337" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{keskinopeus}$</div></foreignObject>
  <rect x="78" y="362" width="132" height="28" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="365" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Delta x = \tfrac{v_0 + v}{2}\,t$</div></foreignObject>
  <path d="M4,395.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,406)">
  <path d="M9,52 L61,52" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M57.1,49.8 L61,52 L57.1,54.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M9,52 L9,5" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M6.8,8.9 L9,5 L11.2,8.9" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46.5" y="53" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$t$</div></foreignObject>
  <foreignObject x="10.5" y="0" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$x$</div></foreignObject>
  <path d="M24,37 H46 V20.5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M9,48 L55,14" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="26" y="37.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta t$</div></foreignObject>
  <foreignObject x="46" y="23.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta x$</div></foreignObject>
  </g>
  <foreignObject x="78" y="400" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{nopeus paikkakuvaajasta}$</div></foreignObject>
  <foreignObject x="78" y="425" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kulmakerroin}$</div></foreignObject>
  <rect x="78" y="450" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="451.5" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$v = \Delta x/\Delta t$</div></foreignObject>
  <path d="M4,479.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,490)">
  <path d="M9,52 L61,52" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M57.1,49.8 L61,52 L57.1,54.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M9,52 L9,5" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M6.8,8.9 L9,5 L11.2,8.9" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46.5" y="53" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$t$</div></foreignObject>
  <foreignObject x="10.5" y="0" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$v$</div></foreignObject>
  <path d="M24,37 H46 V20.5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M9,48 L55,14" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="26" y="37.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta t$</div></foreignObject>
  <foreignObject x="46" y="23.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta v$</div></foreignObject>
  </g>
  <foreignObject x="78" y="484" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kiihtyvyys nopeuskuvaajasta}$</div></foreignObject>
  <foreignObject x="78" y="509" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kulmakerroin}$</div></foreignObject>
  <rect x="78" y="534" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="535.5" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$a = \Delta v/\Delta t$</div></foreignObject>
  <path d="M4,563.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,568)">
  <path d="M16,52 V40 L50,16 V52 Z" fill="#dfe6d5" stroke-linejoin="round"/>
  <path d="M9,52 L61,52" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M57.1,49.8 L61,52 L57.1,54.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M9,52 L9,5" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M6.8,8.9 L9,5 L11.2,8.9" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46.5" y="53" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$t$</div></foreignObject>
  <foreignObject x="10.5" y="0" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$v$</div></foreignObject>
  <path d="M16,40 L50,16" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="26" y="35.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta x$</div></foreignObject>
  </g>
  <foreignObject x="78" y="576" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{siirtymä nopeuskuvaajasta}$</div></foreignObject>
  <foreignObject x="78" y="601" width="143" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kuvaajan alla}$</div></foreignObject>
  <rect x="229" y="599" width="84" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="233" y="600.5" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\text{pinta-ala}$</div></foreignObject>
  <path d="M4,635.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-2" viewBox="0 0 702 360" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Katso, mitä tehtävässä tiedetään tai mikä kuvaaja on annettu. Jokaisen tunnusmerkin alla on tilannekuva. Vakionopeus: paikka ajan mukaan on x on x nolla plus v t. Kuvassa auto on aika-akselilla paikassa x nolla ja myöhemmin paikassa x, ja nopeus osoittaa oikealle. Kiihtyvyys on vakio: nopeus ajan mukaan on v on v nolla plus a t. Kuvassa auto on alussa nopeudella v nolla ja myöhemmin suuremmalla nopeudella v, ja kiihtyvyys osoittaa oikealle. Kiihtyvyys on vakio ja matkaa kysytään: paikka on x nolla plus v nolla t plus puolet a t toiseen. Kuvassa auto lähtee paikasta x nolla nopeudella v nolla ja kiihtyy paikkaan x. Vakiokiihtyvyys, a ei tiedossa: keskinopeus, jolloin siirtymä on alku- ja loppunopeuden keskiarvo kertaa aika. Kuvassa on nopeuskuvaaja, jossa suora nousee arvosta v nolla arvoon v ja katkoviiva näyttää keskiarvon. Nopeus paikkakuvaajasta: kulmakerroin, v on delta x per delta t. Kuvassa on paikkakuvaajan suora ja sen kulmakertoimen kolmio, jonka sivut ovat delta t ja delta x. Kiihtyvyys nopeuskuvaajasta: kulmakerroin, a on delta v per delta t. Kuvassa on nopeuskuvaajan suora ja sen kulmakertoimen kolmio, jonka sivut ovat delta t ja delta v. Matka nopeuskuvaajasta: kuvaajan ja aika-akselin väliin jäävä pinta-ala. Kuvassa nopeuskuvaajan suoran alle jäävä alue on väritetty ja siihen on merkitty delta x." class="fig-rows2" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="223" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="233" y="4" width="465" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{kuvaaja vai kaava? katso, mitä tiedät}$</div></foreignObject>
  <path d="M4,29.5 h694" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,40)">
  <path d="M2,46 L62,46" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M58.1,43.8 L62,46 L58.1,48.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13,43.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="2" y="49" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$x_0$</div></foreignObject>
  <path d="M43,43.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="36.5" y="49" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$x$</div></foreignObject>
  <rect x="4" y="34" width="18" height="8" rx="2.5" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-dasharray="2.5 2"/>
  <circle cx="8" cy="43.5" r="2.4" fill="none" stroke="#7d9a86" stroke-width="1.2"/>
  <circle cx="18" cy="43.5" r="2.4" fill="none" stroke="#7d9a86" stroke-width="1.2"/>
  <rect x="34" y="34" width="18" height="8" rx="2.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="38" cy="43.5" r="2.4" fill="#1a4b2e"/>
  <circle cx="48" cy="43.5" r="2.4" fill="#1a4b2e"/>
  <path d="M36,24 L54,24" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M49.2,21.4 L54,24 L49.2,26.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="34" y="7" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{vakionopeus}$</div></foreignObject>
  <foreignObject x="78" y="59" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{paikka ajan mukaan}$</div></foreignObject>
  <rect x="78" y="84" width="116" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="85.5" width="108" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$x = x_0 + vt$</div></foreignObject>
  <path d="M4,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,40)">
  <path d="M2,56 L62,56" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M58.1,53.8 L62,56 L58.1,58.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="3" y="44" width="18" height="8" rx="2.5" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-dasharray="2.5 2"/>
  <circle cx="7" cy="53.5" r="2.4" fill="none" stroke="#7d9a86" stroke-width="1.2"/>
  <circle cx="17" cy="53.5" r="2.4" fill="none" stroke="#7d9a86" stroke-width="1.2"/>
  <rect x="31" y="44" width="18" height="8" rx="2.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="35" cy="53.5" r="2.4" fill="#1a4b2e"/>
  <circle cx="45" cy="53.5" r="2.4" fill="#1a4b2e"/>
  <path d="M4,36 L16,36" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M11.2,33.4 L16,36 L11.2,38.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="-5" y="20" width="30" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}_0$</div></foreignObject>
  <path d="M32,36 L56,36" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round"/>
  <path d="M51.2,33.4 L56,36 L51.2,38.6" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="35" y="20" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M22,10 L42,10" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M37.2,7.4 L42,10 L37.2,12.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="39" y="2" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{a}$</div></foreignObject>
  </g>
  <foreignObject x="436" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kiihtyvyys on vakio}$</div></foreignObject>
  <foreignObject x="436" y="59" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{nopeus ajan mukaan}$</div></foreignObject>
  <rect x="436" y="84" width="116" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="85.5" width="108" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$v = v_0 + at$</div></foreignObject>
  <path d="M362,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,126)">
  <path d="M2,46 L62,46" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M58.1,43.8 L62,46 L58.1,48.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M12,43.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="1" y="49" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$x_0$</div></foreignObject>
  <path d="M44,43.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="37.5" y="49" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$x$</div></foreignObject>
  <rect x="3" y="34" width="18" height="8" rx="2.5" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-dasharray="2.5 2"/>
  <circle cx="7" cy="43.5" r="2.4" fill="none" stroke="#7d9a86" stroke-width="1.2"/>
  <circle cx="17" cy="43.5" r="2.4" fill="none" stroke="#7d9a86" stroke-width="1.2"/>
  <rect x="35" y="34" width="18" height="8" rx="2.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="39" cy="43.5" r="2.4" fill="#1a4b2e"/>
  <circle cx="49" cy="43.5" r="2.4" fill="#1a4b2e"/>
  <path d="M4,27 L16,27" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M11.2,24.4 L16,27 L11.2,29.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="-5" y="11" width="30" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}_0$</div></foreignObject>
  <path d="M30,12 L50,12" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M45.2,9.4 L50,12 L45.2,14.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46" y="4" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{a}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kiihtyvyys on vakio, matka?}$</div></foreignObject>
  <foreignObject x="78" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{paikka ajan mukaan}$</div></foreignObject>
  <rect x="78" y="168" width="196" height="28" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="171" width="188" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$x = x_0 + v_0 t + \tfrac12 at^2$</div></foreignObject>
  <path d="M4,201.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,126)">
  <path d="M15,52 V38 L51,16 V52 Z" fill="#dfe6d5" stroke-linejoin="round"/>
  <path d="M15,52 L61,52" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M57.1,49.8 L61,52 L57.1,54.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M15,52 L15,5" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M12.8,8.9 L15,5 L17.2,8.9" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46.5" y="53" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$t$</div></foreignObject>
  <path d="M15,27 H51" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M15,38 L51,16" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="-4" y="31" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$v_0$</div></foreignObject>
  <foreignObject x="50.5" y="6" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$v$</div></foreignObject>
  <foreignObject x="18" y="33" width="30" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\tfrac{v_0+v}{2}$</div></foreignObject>
  </g>
  <foreignObject x="436" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{vakiokiihtyvyys, a ei tiedossa}$</div></foreignObject>
  <foreignObject x="436" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{keskinopeus}$</div></foreignObject>
  <rect x="436" y="168" width="132" height="28" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="171" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Delta x = \tfrac{v_0 + v}{2}\,t$</div></foreignObject>
  <path d="M362,201.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,212)">
  <path d="M9,52 L61,52" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M57.1,49.8 L61,52 L57.1,54.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M9,52 L9,5" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M6.8,8.9 L9,5 L11.2,8.9" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46.5" y="53" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$t$</div></foreignObject>
  <foreignObject x="10.5" y="0" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$x$</div></foreignObject>
  <path d="M24,37 H46 V20.5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M9,48 L55,14" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="26" y="37.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta t$</div></foreignObject>
  <foreignObject x="46" y="23.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta x$</div></foreignObject>
  </g>
  <foreignObject x="78" y="206" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{nopeus paikkakuvaajasta}$</div></foreignObject>
  <foreignObject x="78" y="231" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kulmakerroin}$</div></foreignObject>
  <rect x="78" y="256" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="257.5" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$v = \Delta x/\Delta t$</div></foreignObject>
  <path d="M4,285.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,212)">
  <path d="M9,52 L61,52" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M57.1,49.8 L61,52 L57.1,54.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M9,52 L9,5" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M6.8,8.9 L9,5 L11.2,8.9" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46.5" y="53" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$t$</div></foreignObject>
  <foreignObject x="10.5" y="0" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$v$</div></foreignObject>
  <path d="M24,37 H46 V20.5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M9,48 L55,14" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="26" y="37.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta t$</div></foreignObject>
  <foreignObject x="46" y="23.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta v$</div></foreignObject>
  </g>
  <foreignObject x="436" y="206" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kiihtyvyys nopeuskuvaajasta}$</div></foreignObject>
  <foreignObject x="436" y="231" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kulmakerroin}$</div></foreignObject>
  <rect x="436" y="256" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="257.5" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$a = \Delta v/\Delta t$</div></foreignObject>
  <path d="M362,285.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,290)">
  <path d="M16,52 V40 L50,16 V52 Z" fill="#dfe6d5" stroke-linejoin="round"/>
  <path d="M9,52 L61,52" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M57.1,49.8 L61,52 L57.1,54.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M9,52 L9,5" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M6.8,8.9 L9,5 L11.2,8.9" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46.5" y="53" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$t$</div></foreignObject>
  <foreignObject x="10.5" y="0" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$v$</div></foreignObject>
  <path d="M16,40 L50,16" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="26" y="35.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta x$</div></foreignObject>
  </g>
  <foreignObject x="78" y="298" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{siirtymä nopeuskuvaajasta}$</div></foreignObject>
  <foreignObject x="78" y="323" width="143" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kuvaajan alla}$</div></foreignObject>
  <rect x="229" y="321" width="84" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="233" y="322.5" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\text{pinta-ala}$</div></foreignObject>
  <path d="M4,357.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-3" viewBox="0 0 1060 280" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Katso, mitä tehtävässä tiedetään tai mikä kuvaaja on annettu. Jokaisen tunnusmerkin alla on tilannekuva. Vakionopeus: paikka ajan mukaan on x on x nolla plus v t. Kuvassa auto on aika-akselilla paikassa x nolla ja myöhemmin paikassa x, ja nopeus osoittaa oikealle. Kiihtyvyys on vakio: nopeus ajan mukaan on v on v nolla plus a t. Kuvassa auto on alussa nopeudella v nolla ja myöhemmin suuremmalla nopeudella v, ja kiihtyvyys osoittaa oikealle. Kiihtyvyys on vakio ja matkaa kysytään: paikka on x nolla plus v nolla t plus puolet a t toiseen. Kuvassa auto lähtee paikasta x nolla nopeudella v nolla ja kiihtyy paikkaan x. Vakiokiihtyvyys, a ei tiedossa: keskinopeus, jolloin siirtymä on alku- ja loppunopeuden keskiarvo kertaa aika. Kuvassa on nopeuskuvaaja, jossa suora nousee arvosta v nolla arvoon v ja katkoviiva näyttää keskiarvon. Nopeus paikkakuvaajasta: kulmakerroin, v on delta x per delta t. Kuvassa on paikkakuvaajan suora ja sen kulmakertoimen kolmio, jonka sivut ovat delta t ja delta x. Kiihtyvyys nopeuskuvaajasta: kulmakerroin, a on delta v per delta t. Kuvassa on nopeuskuvaajan suora ja sen kulmakertoimen kolmio, jonka sivut ovat delta t ja delta v. Matka nopeuskuvaajasta: kuvaajan ja aika-akselin väliin jäävä pinta-ala. Kuvassa nopeuskuvaajan suoran alle jäävä alue on väritetty ja siihen on merkitty delta x." class="fig-rows3" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="223" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="233" y="4" width="823" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{kuvaaja vai kaava? katso, mitä tiedät}$</div></foreignObject>
  <path d="M4,29.5 h1052" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,42)">
  <path d="M2,46 L62,46" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M58.1,43.8 L62,46 L58.1,48.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13,43.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="2" y="49" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$x_0$</div></foreignObject>
  <path d="M43,43.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="36.5" y="49" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$x$</div></foreignObject>
  <rect x="4" y="34" width="18" height="8" rx="2.5" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-dasharray="2.5 2"/>
  <circle cx="8" cy="43.5" r="2.4" fill="none" stroke="#7d9a86" stroke-width="1.2"/>
  <circle cx="18" cy="43.5" r="2.4" fill="none" stroke="#7d9a86" stroke-width="1.2"/>
  <rect x="34" y="34" width="18" height="8" rx="2.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="38" cy="43.5" r="2.4" fill="#1a4b2e"/>
  <circle cx="48" cy="43.5" r="2.4" fill="#1a4b2e"/>
  <path d="M36,24 L54,24" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M49.2,21.4 L54,24 L49.2,26.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="34" y="7" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="36" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{vakionopeus}$</div></foreignObject>
  <foreignObject x="78" y="61" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{paikka ajan mukaan}$</div></foreignObject>
  <rect x="78" y="86" width="116" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="87.5" width="108" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$x = x_0 + vt$</div></foreignObject>
  <path d="M4,117.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,42)">
  <path d="M2,56 L62,56" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M58.1,53.8 L62,56 L58.1,58.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="3" y="44" width="18" height="8" rx="2.5" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-dasharray="2.5 2"/>
  <circle cx="7" cy="53.5" r="2.4" fill="none" stroke="#7d9a86" stroke-width="1.2"/>
  <circle cx="17" cy="53.5" r="2.4" fill="none" stroke="#7d9a86" stroke-width="1.2"/>
  <rect x="31" y="44" width="18" height="8" rx="2.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="35" cy="53.5" r="2.4" fill="#1a4b2e"/>
  <circle cx="45" cy="53.5" r="2.4" fill="#1a4b2e"/>
  <path d="M4,36 L16,36" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M11.2,33.4 L16,36 L11.2,38.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="-5" y="20" width="30" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}_0$</div></foreignObject>
  <path d="M32,36 L56,36" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round"/>
  <path d="M51.2,33.4 L56,36 L51.2,38.6" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="35" y="20" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M22,10 L42,10" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M37.2,7.4 L42,10 L37.2,12.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="39" y="2" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{a}$</div></foreignObject>
  </g>
  <foreignObject x="436" y="36" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kiihtyvyys on vakio}$</div></foreignObject>
  <foreignObject x="436" y="61" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{nopeus ajan mukaan}$</div></foreignObject>
  <rect x="436" y="86" width="116" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="87.5" width="108" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$v = v_0 + at$</div></foreignObject>
  <path d="M362,117.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,42)">
  <path d="M2,46 L62,46" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M58.1,43.8 L62,46 L58.1,48.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M12,43.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="1" y="49" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$x_0$</div></foreignObject>
  <path d="M44,43.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="37.5" y="49" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$x$</div></foreignObject>
  <rect x="3" y="34" width="18" height="8" rx="2.5" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-dasharray="2.5 2"/>
  <circle cx="7" cy="43.5" r="2.4" fill="none" stroke="#7d9a86" stroke-width="1.2"/>
  <circle cx="17" cy="43.5" r="2.4" fill="none" stroke="#7d9a86" stroke-width="1.2"/>
  <rect x="35" y="34" width="18" height="8" rx="2.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="39" cy="43.5" r="2.4" fill="#1a4b2e"/>
  <circle cx="49" cy="43.5" r="2.4" fill="#1a4b2e"/>
  <path d="M4,27 L16,27" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M11.2,24.4 L16,27 L11.2,29.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="-5" y="11" width="30" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}_0$</div></foreignObject>
  <path d="M30,12 L50,12" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M45.2,9.4 L50,12 L45.2,14.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46" y="4" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{a}$</div></foreignObject>
  </g>
  <foreignObject x="794" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kiihtyvyys on vakio, matka?}$</div></foreignObject>
  <foreignObject x="794" y="59" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{paikka ajan mukaan}$</div></foreignObject>
  <rect x="794" y="84" width="196" height="28" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="87" width="188" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$x = x_0 + v_0 t + \tfrac12 at^2$</div></foreignObject>
  <path d="M720,117.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,130)">
  <path d="M15,52 V38 L51,16 V52 Z" fill="#dfe6d5" stroke-linejoin="round"/>
  <path d="M15,52 L61,52" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M57.1,49.8 L61,52 L57.1,54.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M15,52 L15,5" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M12.8,8.9 L15,5 L17.2,8.9" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46.5" y="53" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$t$</div></foreignObject>
  <path d="M15,27 H51" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M15,38 L51,16" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="-4" y="31" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$v_0$</div></foreignObject>
  <foreignObject x="50.5" y="6" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$v$</div></foreignObject>
  <foreignObject x="18" y="33" width="30" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\tfrac{v_0+v}{2}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="122" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{vakiokiihtyvyys, a ei tiedossa}$</div></foreignObject>
  <foreignObject x="78" y="147" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{keskinopeus}$</div></foreignObject>
  <rect x="78" y="172" width="132" height="28" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="175" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Delta x = \tfrac{v_0 + v}{2}\,t$</div></foreignObject>
  <path d="M4,205.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,130)">
  <path d="M9,52 L61,52" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M57.1,49.8 L61,52 L57.1,54.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M9,52 L9,5" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M6.8,8.9 L9,5 L11.2,8.9" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46.5" y="53" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$t$</div></foreignObject>
  <foreignObject x="10.5" y="0" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$x$</div></foreignObject>
  <path d="M24,37 H46 V20.5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M9,48 L55,14" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="26" y="37.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta t$</div></foreignObject>
  <foreignObject x="46" y="23.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta x$</div></foreignObject>
  </g>
  <foreignObject x="436" y="124" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{nopeus paikkakuvaajasta}$</div></foreignObject>
  <foreignObject x="436" y="149" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kulmakerroin}$</div></foreignObject>
  <rect x="436" y="174" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="175.5" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$v = \Delta x/\Delta t$</div></foreignObject>
  <path d="M362,205.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,130)">
  <path d="M9,52 L61,52" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M57.1,49.8 L61,52 L57.1,54.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M9,52 L9,5" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M6.8,8.9 L9,5 L11.2,8.9" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46.5" y="53" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$t$</div></foreignObject>
  <foreignObject x="10.5" y="0" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$v$</div></foreignObject>
  <path d="M24,37 H46 V20.5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M9,48 L55,14" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="26" y="37.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta t$</div></foreignObject>
  <foreignObject x="46" y="23.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta v$</div></foreignObject>
  </g>
  <foreignObject x="794" y="124" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kiihtyvyys nopeuskuvaajasta}$</div></foreignObject>
  <foreignObject x="794" y="149" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kulmakerroin}$</div></foreignObject>
  <rect x="794" y="174" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="175.5" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$a = \Delta v/\Delta t$</div></foreignObject>
  <path d="M720,205.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,210)">
  <path d="M16,52 V40 L50,16 V52 Z" fill="#dfe6d5" stroke-linejoin="round"/>
  <path d="M9,52 L61,52" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M57.1,49.8 L61,52 L57.1,54.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M9,52 L9,5" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M6.8,8.9 L9,5 L11.2,8.9" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46.5" y="53" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$t$</div></foreignObject>
  <foreignObject x="10.5" y="0" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$v$</div></foreignObject>
  <path d="M16,40 L50,16" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="26" y="35.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta x$</div></foreignObject>
  </g>
  <foreignObject x="78" y="218" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{siirtymä nopeuskuvaajasta}$</div></foreignObject>
  <foreignObject x="78" y="243" width="143" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kuvaajan alla}$</div></foreignObject>
  <rect x="229" y="241" width="84" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="233" y="242.5" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\text{pinta-ala}$</div></foreignObject>
  <path d="M4,277.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>

Kokeen liiketehtävä alkaa näin. Ensin valitset koordinaatiston. Sitten tunnistat, millaista liike on: onko nopeus vakio eli sama koko ajan, vai onko kiihtyvyys vakio? Vasta sen jälkeen kirjoitat yhtälön.

Nyt voimme vastata alun kysymykseen. Nopeus kertoo, montako metriä vaunu kulkee sekunnissa. Siksi nopeuden ja ajan tulo on metrejä. $(t,v)$-kuvaajan alle jäävä pinta-ala on juuri tämä tulo laskettuna yhteen koko matkalta. Se on siis siirtymä. Tutki-tehtävän raitiovaunu kulki pysäkiltä toiselle $450\,\text{m}$.

## Kaava: Liikkeen yhtälöt ja kuvaajat

### Tasainen liike

Keskinopeus on siirtymä jaettuna ajalla, joka siihen kului:

```kaavat
keskinopeus :: \overline{v}_\text{k} = \frac{\Delta\overline{x}}{\Delta t}
```

Tässä $\Delta\overline{x}$ on siirtymä ($\text{m}$) ja $\Delta t$ on kulunut aika ($\text{s}$). Kun liike on suoraviivaista, riittää etumerkillinen siirtymä $\Delta x = x_2 - x_1$. Silloin keskinopeus on $v_\text{k} = \tfrac{\Delta x}{\Delta t}$. Oletetaan, että nopeus $v$ on vakio ja kappale on hetkellä $t = 0$ paikassa $x_0$. Silloin

```latex
x = x_0 + v\,t
```

Tämä on $(t,x)$-kuvaajan suora. $x_0$ on kohta, jossa suora leikkaa paikka-akselin, ja $v$ on suoran kulmakerroin. Paikka on suoraan verrannollinen aikaan vain silloin, kun $x_0 = 0$. Suoraan verrannollinen tarkoittaa, että kun aika kaksinkertaistuu, myös paikka kaksinkertaistuu.

### Tasaisesti kiihtyvä liike

Kiihtyvyys on nopeuden muutos aikayksikköä kohti:

```kaavat
keskikiihtyvyys :: \overline{a}_\text{k} = \frac{\Delta\overline{v}}{\Delta t}
```

Tässä $\Delta\overline{v}$ on nopeuden muutos ($\text{m/s}$), $\Delta t$ kulunut aika ($\text{s}$) ja $\overline{a}_\text{k}$ keskikiihtyvyys ($\text{m/s}^2$). Kun kappale liikkuu suoraa viivaa pitkin, riittää kiihtyvyys etumerkin kanssa: $a = \tfrac{\Delta v}{\Delta t}$. Jos kiihtyvyys on vakio, keskikiihtyvyys on sama kuin kiihtyvyys joka hetki.

Oletetaan, että kiihtyvyys on vakio ja kappale liikkuu suoraa viivaa pitkin. Silloin nopeus ja paikka hetkellä $t$ ovat

```kaavat
nopeus tasaisesti kiihtyvässä suoraviivaisessa liikkeessä :: v = v_0 + a\,t
paikka tasaisesti kiihtyvässä suoraviivaisessa liikkeessä :: x = x_0 + v_0\,t + \tfrac{1}{2}\,a\,t^2
```

Tässä $v_0$ on alkunopeus ($\text{m/s}$) ja $a$ on kiihtyvyys ($\text{m/s}^2$). Vauhti eli nopeuden suuruus kasvaa, kun $a$ ja $v$ ovat samansuuntaiset. Vauhti pienenee, kun ne ovat vastakkaissuuntaiset. Vapaassa pudotuksessa $a = g = 9{,}81\,\text{m/s}^2$ alaspäin, kun ilmanvastus on pieni.

```pysahdy
Kappale liikkuu positiiviseen suuntaan ja sen kiihtyvyys on negatiivinen. Kasvaako vai pieneekö vauhti?
---
Vauhti pienenee. Nopeus ja kiihtyvyys ovat vastakkaissuuntaiset.
```

### Kulmakerroin ja pinta-ala

Kun $(t,x)$-kuvaaja on kaareva, hetkellinen eli juuri tietyllä hetkellä oleva nopeus on tangentin kulmakerroin $k$. Tangentti on suora, joka sivuaa eli koskettaa käyrää yhdessä pisteessä. Jos suhde lasketaan käyrän kahden pisteen kautta, saadaan keskinopeus eli koko välin nopeuden keskiarvo. Siirtymä on $(t,v)$-kuvaajan ja aika-akselin välinen pinta-ala. Akselin alapuolella oleva osa lasketaan negatiivisena.

```pysahdy
Osa $(t,v)$-kuvaajasta on aika-akselin alapuolella. Miten tämä osa vaikuttaa siirtymään?
---
Alapuolella oleva pinta-ala lasketaan negatiivisena. Siksi se pienentää siirtymää.
```

<svg data-fig="kuvaajat" viewBox="0 0 440 650" role="img" aria-label="Kaavakuva: yksi liike kahtena kuvaajana. Kuvaajilla on sama aika-akseli. Alhaalla on nopeuden kuvaaja. Nopeus kasvaa nollasta tasaisesti hetkeen t1 asti. Se pysyy vakiona hetkeen t2 asti. Sitten se pienenee tasaisesti nollaan hetkellä t3. Kuvaajan alle jäävä alue on vihreä. Sen pinta-ala on siirtymä Δx. Ylhäällä on paikan kuvaaja. Ensin on käyrä, joka kaartuu ylöspäin. Sitten on nouseva suora. Lopuksi on käyrä, joka loivenee vaakasuoraksi. Paikka kasvaa koko liikkeen aikana yhteensä Δx. Käyrän pisteeseen P on piirretty sininen tangentti. Sen kulmakerroin k on nopeus v_P. Sama arvo on merkitty myös alempaan kuvaajaan." style="max-width:100%;font-size:21px">
  <line x1="49" y1="280" x2="370" y2="280" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M382,280 L369,286 L369,274 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="50" y1="281" x2="50" y2="60" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M50,48 L56,61 L44,61 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="127.5" y1="280" x2="127.5" y2="287" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="244" y1="280" x2="244" y2="287" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="321" y1="280" x2="321" y2="287" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="388" y="267.5" width="19" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:21px">$t$</div></foreignObject>
  <foreignObject x="40" y="19.5" width="19" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:21px">$x$</div></foreignObject>
  <line x1="49" y1="590" x2="370" y2="590" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M382,590 L369,596 L369,584 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="50" y1="591" x2="50" y2="400" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M50,388 L56,401 L44,401 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="127.5" y1="590" x2="127.5" y2="597" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="244" y1="590" x2="244" y2="597" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="321" y1="590" x2="321" y2="597" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="388" y="577.5" width="19" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:21px">$t$</div></foreignObject>
  <foreignObject x="40" y="359.5" width="19" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:21px">$v$</div></foreignObject>
  <polygon points="50,590 127.5,451.5 244,451.5 321,590" fill="#b2f2bb" fill-opacity="0.8"/>
  <line x1="127.5" y1="241" x2="127.5" y2="451.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="244" y1="124.5" x2="244" y2="451.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="321" y1="85.5" x2="321" y2="590" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <polyline points="50,280 52.5,280 54.5,280 57,279.5 59,279.5 61.5,279 63.5,279 66,278.5 68,278 70.5,277.5 72.5,276.5 75,276 77,275 79.5,274.5 81.5,273.5 84,272.5 86,271.5 88.5,270.5 90.5,269.5 93,268 95,267 97.5,265.5 99.5,264 102,262.5 104,261 106.5,259.5 109,257.5 111,256 113.5,254 115.5,252 118,250 120,248 122.5,246 124.5,244 127,242 129,239.5 131.5,237 133.5,235 136,232.5 138,230.5 140.5,228 142.5,226 145,223.5 147,221.5 149.5,219 151.5,217 154,214.5 156,212.5 158.5,210 161,207.5 163,205.5 165.5,203 167.5,201 170,198.5 172,196.5 174.5,194 176.5,192 179,189.5 181,187.5 183.5,185 185.5,183 188,180.5 190,178 192.5,176 194.5,173.5 197,171.5 199,169 201.5,167 203.5,164.5 206,162.5 208,160 210.5,158 213,155.5 215,153.5 217.5,151 219.5,149 222,146.5 224,144 226.5,142 228.5,139.5 231,137.5 233,135 235.5,133 237.5,130.5 240,128.5 242,126 244.5,124 246.5,121.5 249,119.5 251,117.5 253.5,115.5 255.5,113.5 258,111.5 260,109.5 262.5,108 264.5,106 267,104.5 269.5,103 271.5,101.5 274,100 276,99 278.5,97.5 280.5,96.5 283,95 285,94 287.5,93 289.5,92 292,91 294,90.5 296.5,89.5 298.5,89 301,88 303,87.5 305.5,87 307.5,86.5 310,86.5 312,86 314.5,86 316.5,85.5 319,85.5 321,85.5" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <polyline points="321,85.5 352,85.5" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <polyline points="50,590 127.5,451.5 244,451.5 321,590 352,590" fill="none" stroke="#1971c2" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/>
  <polyline points="90.5,270.5 158.5,223" fill="none" stroke="#1971c2" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="8 6"/>
  <line x1="104" y1="261" x2="104" y2="493" stroke="#1971c2" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="3 4"/>
  <circle cx="104" cy="261" r="7" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <foreignObject x="73" y="244.5" width="19" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:21px">$P$</div></foreignObject>
  <foreignObject x="164.5" y="238.5" width="52" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:21px;color:#1971c2">$k = v_\text{P}$</div></foreignObject>
  <circle cx="104" cy="493" r="7" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <foreignObject x="62" y="466.5" width="30" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:21px">$v_\text{P}$</div></foreignObject>
  <foreignObject x="170.5" y="515" width="30" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:21px;color:#2b8a3e">$\Delta x$</div></foreignObject>
  <line x1="350" y1="280" x2="356" y2="280" stroke="#2b8a3e" stroke-width="2" stroke-linecap="butt"/>
  <line x1="350" y1="85.5" x2="356" y2="85.5" stroke="#2b8a3e" stroke-width="2" stroke-linecap="butt"/>
  <line x1="356" y1="280" x2="356" y2="85.5" stroke="#2b8a3e" stroke-width="2.5" stroke-linecap="butt"/>
  <foreignObject x="364" y="170.5" width="30" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:21px;color:#2b8a3e">$\Delta x$</div></foreignObject>
  <foreignObject x="112.5" y="601.5" width="30" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:21px">$t_1$</div></foreignObject>
  <foreignObject x="229" y="601.5" width="30" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:21px">$t_2$</div></foreignObject>
  <foreignObject x="306" y="601.5" width="30" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:21px">$t_3$</div></foreignObject>
  <foreignObject x="21" y="597.5" width="19" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:21px">$0$</div></foreignObject>
  <foreignObject x="21" y="287.5" width="19" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:21px">$0$</div></foreignObject>
</svg>

Tasaisesti kiihtyvässä liikkeessä nopeus muuttuu tasaisesti. Ajassa $t$ ($\text{s}$) nopeus muuttuu alkunopeudesta $v_0$ loppunopeuteen $v$ ($\text{m/s}$). Silloin $(t,v)$-kuvaaja on suora, ja sen alle jäävä alue on puolisuunnikas eli nelikulmio, jonka kaksi sivua on yhdensuuntaisia.

<svg data-fig="puolisuunnikas" viewBox="0 0 440 330" role="img" aria-label="Kaavakuva tasaisesti kiihtyvän liikkeen nopeuden kuvaajasta. Kuvassa ei ole lukuarvoja. Nopeus kasvaa tasaisesti. Hetkellä 0 nopeus on alkunopeus v0, ja hetkellä t nopeus on v. Siksi kuvaaja on nouseva suora. Kuvaajan ja aika-akselin välissä on vihreä puolisuunnikas. Sen pinta-ala on siirtymä Δx. Puolisuunnikkaan yhdensuuntaiset sivut ovat v0 ja v. Sivujen välimatka on t." style="max-width:100%;font-size:21px">
  <line x1="59" y1="280" x2="370" y2="280" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M382,280 L369,286 L369,274 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="60" y1="281" x2="60" y2="40" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M60,28 L66,41 L54,41 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="317" y1="280" x2="317" y2="287" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="388" y="267.5" width="19" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:21px">$t$</div></foreignObject>
  <foreignObject x="50" y="-0.5" width="19" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:21px">$v$</div></foreignObject>
  <polygon points="60,280 60,206 317,94.5 317,280" fill="#b2f2bb" fill-opacity="0.8"/>
  <line x1="317" y1="94.5" x2="317" y2="280" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="60" y1="94.5" x2="317" y2="94.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <polyline points="60,206 317,94.5" fill="none" stroke="#1971c2" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/>
  <circle cx="60" cy="206" r="7" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="317" cy="94.5" r="7" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <foreignObject x="18" y="193.5" width="30" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:21px">$v_0$</div></foreignObject>
  <foreignObject x="29" y="82" width="19" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:21px">$v$</div></foreignObject>
  <foreignObject x="307.5" y="291.5" width="19" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:21px">$t$</div></foreignObject>
  <foreignObject x="31" y="287.5" width="19" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:21px">$0$</div></foreignObject>
  <foreignObject x="173.5" y="223" width="30" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:21px;color:#2b8a3e">$\Delta x$</div></foreignObject>
</svg>

```johda
Kappale liikkuu suoraa rataa tasaisesti kiihtyvästi. Ajassa $t$ sen nopeus muuttuu alkunopeudesta $v_0$ nopeuteen $v$. Johda kappaleen siirtymä $\Delta x$ nopeuksien $v_0$ ja $v$ sekä ajan $t$ avulla.
---
Siirtymä on $\Delta x = x - x_0$. Käytetään kaavaa paikka tasaisesti kiihtyvässä suoraviivaisessa liikkeessä. Se antaa siirtymän alkunopeuden, kiihtyvyyden ja ajan avulla:

$$\Delta x = x - x_0 = v_0\,t + \tfrac{1}{2}\,a\,t^2$$

Kysytyssä tuloksessa ei ole kiihtyvyyttä. Siksi kiihtyvyys lausutaan nopeuksien avulla. Käytetään kaavaa nopeus tasaisesti kiihtyvässä suoraviivaisessa liikkeessä, $v = v_0 + a\,t$. Siitä saadaan

$$a\,t = v - v_0$$

Viimeinen termi kirjoitetaan muotoon $\tfrac{1}{2}\,(a\,t)\,t$. Siihen sijoitetaan $a\,t$:

$$\Delta x = v_0\,t + \tfrac{1}{2}\,(v - v_0)\,t$$

Puretaan sulkeet. Sitten yhdistetään termit, joissa on alkunopeus:

$$\Delta x = \tfrac{1}{2}\,v_0\,t + \tfrac{1}{2}\,v\,t = \frac{v_0 + v}{2}\,t$$

Sama tulos saadaan myös $(t,v)$-kuvaajan pinta-alana. Puolisuunnikkaan yhdensuuntaiset sivut ovat $v_0$ ja $v$, ja sen korkeus on $t$. Puolisuunnikkaan ala on sivujen keskiarvo kertaa korkeus. Tasaisesti kiihtyvässä liikkeessä keskinopeus on siis alkunopeuden ja loppunopeuden keskiarvo.
```

### Kaksi kappaletta ja mittausaineisto

Kahden kappaleen paikat kirjoitetaan samassa koordinaatistossa. Kappaleet kohtaavat eli ovat samassa paikassa, kun

```latex
x_\text{A}(t) = x_\text{B}(t)
```

$(t,x)$-kuvaajassa kohtaaminen on kohta, jossa viivat leikkaavat eli menevät ristiin. Ylempänä oleva viiva tarkoittaa suurempaa paikkakoordinaattia. Ajatellaan, että takana oleva kappale on aluksi hitaampi ja kiihtyy. Silloin kappaleiden välimatka on suurimmillaan, kun niiden nopeudet ovat yhtä suuret.

Mittauspisteisiin sovitetaan suora tai käyrä. Sovitus tarkoittaa, että piirretään suora tai käyrä, joka kulkee mahdollisimman lähellä mittauspisteitä. Kun liike on tasaisesti kiihtyvää, käyrä on toisen asteen polynomi $x = A\,t^2 + B\,t + C$. Se on lauseke, jossa on $t^2$-termi, $t$-termi ja vakio. Luvut $A$, $B$ ja $C$ ovat kertoimia eli termien kertojia. Kiihtyvyys saadaan kertoimesta $A$: $a = 2A$. Jos $A$ on $\text{m/s}^2$, myös kiihtyvyys $a$ on yksikössä $\text{m/s}^2$.

## Yleisiä virheitä {Virheet}

- **Virhe: $(t,x)$-kuvaaja luetaan kuvana radasta.** Nouseva viiva tarkoittaa, että paikka kasvaa. Se ei tarkoita ylämäkeä.
- **Virhe: Nopeus luetaan $x : t$, vaikka pitää lukea $\Delta x : \Delta t$.** Alkupaikka ei ole nopeutta.
- **Virhe: Kulmakerroin lasketaan kahdesta vierekkäisestä mittauspisteestä.** Lue kulmakerroin sovitetulta suoralta tai tangentilta. Käytä kahta pistettä, jotka ovat kaukana toisistaan.
- **Virhe: Negatiivinen kiihtyvyys luetaan aina hidastumiseksi.** Vauhti pienenee vain silloin, kun kiihtyvyys ja nopeus ovat vastakkaissuuntaiset.
- **Virhe: Lakipisteessä kiihtyvyys on nolla.** Lakipiste on radan korkein kohta. Siinä nopeus on hetken nolla, mutta kiihtyvyys on yhä $g$ alaspäin.
- **Virhe: $(t,v)$-kuvaajien leikkauspiste luetaan kohtaamiseksi.** Leikkauspisteessä nopeudet ovat yhtä suuret. Kohtaamisessa paikat ovat yhtä suuret.
- **Virhe: Yksiköt sekaisin.** Muunna yksiköt ennen sijoitusta. Sijoita myös yksiköt: $$
\begin{aligned}
&72\,\text{km/h} \\
&= \dfrac{72 \cdot 1000\,\text{m}}{3600\,\text{s}} \\
&= 20\,\text{m/s}
\end{aligned}
$$.

## Kertaa tarvittaessa {Kertaa}

- Tasainen liike, $x = x_0 + vt$ ja yksikkömuunnokset: [*Tasainen liike – nopeus, paikka ja kuvaajat*](fy1-5.html).
- Paikka, siirtymä, keskinopeus ja $(t,x)$-kuvaajan kulmakerroin: [*Paikka, nopeus ja tasainen liike kuvaajina*](fy4-1.html).
- Kiihtyvyys, tangentti, pinta-ala ja vapaa pudotus: [*Kiihtyvyys ja tasaisesti kiihtyvä liike*](fy4-2.html).
- Kohtaaminen, ohitus ja suurin välimatka: [*Kahden kappaleen liikkeiden vertailu*](fy4-12.html).
- Suoran sovittaminen ja kulmakerroin aineistosta: [*Graafinen esitys ja suoran sovittaminen*](fy1-4.html). Mittausepävarmuus: [*Mittaaminen ja mittauksen luotettavuus*](fy1-3.html).
