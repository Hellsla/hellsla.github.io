# Tasapaino, ympyräliike ja gravitaatio

> **Miksi** lautasantenni voidaan suunnata kerran ja jättää paikalleen? Televisiosatelliitti kuitenkin kiertää Maata noin $3\,\text{km/s}$:n nopeudella.

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Kuvitus: talvinen ilta maaseudulla. On jo vähän pimeää. Keskellä on punainen puutalo. Katolla on lunta, ja ikkunoissa on valoa. Talon päätyseinässä on lautasantenni. Antenni on suunnattu matalalle taivaalle vasemmalle. Antennista lähtee himmeä katkoviiva televisiosatelliittiin. Satelliitissa on kaksi aurinkopaneelia. Satelliitti on katkoviivakaarella, joka kulkee taivaan poikki. Taivaalla on tähtiä. Taustalla on metsän reuna, ja edessä on lumipenkkoja ja kuusia." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-ympyraliike-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Ydinajatus

Tämän tunnin tehtävät alkavat samalla tavalla kuin mekaniikan tehtävät yleensä: **valitse kappale, piirrä voimakuvio ja kirjoita Newtonin toinen laki**. Tilanne kertoo, millainen kiihtyvyys on.

- **Tasapaino.** Kappale ei etene eikä kierry eli pyöri. Siksi voimien summa on nolla, ja myös momenttien summa on nolla.
- **Tasainen ympyräliike.** Kiihtyvyys osoittaa radan keskipisteeseen. Siksi myös voimien summa osoittaa keskipisteeseen.
- **Satelliitti.** Satelliittiin vaikuttaa vain gravitaatio. Siksi gravitaatiovoima on itse kokonaisvoima.

```pysahdy
Mihin suuntaan voimien summa osoittaa tasaisessa ympyräliikkeessä ja miksi?
---
Radan keskipisteeseen. Kiihtyvyys osoittaa sinne, ja kokonaisvoima osoittaa samaan suuntaan kuin kiihtyvyys.
```

<svg data-fig="kartta" viewBox="0 0 344 702" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Piirrä ensin voimakuvio ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin alla on tilannekuva. Tanko pysyy paikallaan: myös momenttien summa on nolla. Kuvassa lankku lepää tukipisteen päällä, painot G yksi ja G kaksi vaikuttavat kappaleisiin ja etäisyydet tukipisteestä r yksi ja r kaksi on merkitty. Ympyrärata: normaalikiihtyvyys on v toiseen jaettuna r:llä. Kuvassa kappale kiertää ympyrärataa, nopeus v on radan tangentin suuntainen ja normaalikiihtyvyys a n osoittaa kohti keskipistettä. Kulmanopeus annettu: ratanopeus on omega kertaa r. Kuvassa kappale kiertää kulmanopeudella omega etäisyydellä r keskipisteestä ja ratanopeus v on radan tangentin suuntainen. Mikä voima kaartaa rataa: voimien summa on massa kertaa normaalikiihtyvyys. Kuvassa kappale kiertää narun varassa ja narun voima T kaartaa rataa kohti keskipistettä. Kaarre tasaisella tiellä: lepokitka kaartaa, ja kitkavoima on m v toiseen per r. Kuvassa auto ajaa kaarretta ylhäältä päin ja kitkavoima F osoittaa kaarteen keskipisteen suuntaan. Kaksi kappaletta vetää toisiaan: gravitaatiolaki, F g on gamma M m per r toiseen. Kuvassa kaksi kappaletta, massat M ja m, ovat etäisyydellä r toisistaan ja vetävät toisiaan puoleensa. Putoamiskiihtyvyys kysytään: paino on gravitaatiota, m g on gamma M m per r toiseen. Kuvassa kappale on planeetan pinnalla ja siihen vaikuttaa paino G kohti planeetan keskipistettä. Satelliitti kiertää: gravitaatio kaartaa rataa, gamma M m per r toiseen on m v toiseen per r. Kuvassa satelliitti kiertää planeettaa M ympyräradalla, nopeus v on radan tangentin suuntainen ja gravitaatio osoittaa planeettaan." class="fig-rows1" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="336" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="4" y="27" width="336" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{voimakuvio ensin, sitten tunnusmerkki}$</div></foreignObject>
  <path d="M4,51.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,56)">
  <rect x="4" y="32" width="56" height="5" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M32,37 L24,48 L40,48 Z" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <rect x="8" y="23" width="16" height="9" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="48" y="26" width="8" height="6" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M16,27 L16,46" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M18.6,41.2 L16,46 L13.4,41.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="7" y="5.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}_1$</div></foreignObject>
  <path d="M52,29 L52,40" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M54.6,35.2 L52,40 L49.4,35.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="43" y="10.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}_2$</div></foreignObject>
  <path d="M16,32 V58 M13,32 h6 M13,58 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,52 V58 M29,52 h6 M29,58 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="18" y="45.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$r_1$</div></foreignObject>
  <foreignObject x="36" y="45.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$r_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="64" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{tanko pysyy paikallaan}$</div></foreignObject>
  <foreignObject x="78" y="89" width="143" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{myös momentit}$</div></foreignObject>
  <rect x="229" y="87" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="233" y="90" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma M = 0$</div></foreignObject>
  <path d="M4,123.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,134)">
  <path d="M48,36 a20,20 0 1 0 -40,0 a20,20 0 1 0 40,0" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="28" cy="36" r="1.8" fill="#1a4b2e"/>
  <path d="M41,20.5 L51.5,29.5" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M49.6,24.6 L51.5,29.5 L46.2,28.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="51" y="18.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M41,20.5 L32.5,30.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M37.6,28.6 L32.5,30.5 L33.6,25.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="14" y="17.5" width="20" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{a}_\text{n}$</div></foreignObject>
  <circle cx="41" cy="20.5" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  </g>
  <foreignObject x="78" y="128" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{ympyrärata}$</div></foreignObject>
  <foreignObject x="78" y="153" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{normaalikiihtyvyys}$</div></foreignObject>
  <rect x="78" y="178" width="116" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="181" width="108" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$a_\text{n} = v^2/r$</div></foreignObject>
  <path d="M4,207.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,212)">
  <path d="M46,36 a20,20 0 1 0 -40,0 a20,20 0 1 0 40,0" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M26,36 L43.5,26" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="26" cy="36" r="1.8" fill="#1a4b2e"/>
  <path d="M35,36 A9,9 0 0 0 34,31.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="38" y="33.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\omega$</div></foreignObject>
  <foreignObject x="27" y="15.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$r$</div></foreignObject>
  <path d="M43.5,26 L50.5,38" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M50.2,32.6 L50.5,38 L45.6,35.3" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="43.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <circle cx="43.5" cy="26" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  </g>
  <foreignObject x="78" y="220" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kulmanopeus annettu}$</div></foreignObject>
  <foreignObject x="78" y="245" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{ratanopeus}$</div></foreignObject>
  <rect x="210" y="243" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="214" y="246" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$v = \omega r$</div></foreignObject>
  <path d="M4,279.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,290)">
  <path d="M58,30 a20,20 0 1 0 -40,0 a20,20 0 1 0 40,0" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M18,30 H38" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="38" cy="30" r="1.8" fill="#1a4b2e"/>
  <path d="M22,30 L38,30" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M33.2,27.4 L38,30 L33.2,32.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="24" y="34.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{T}$</div></foreignObject>
  <path d="M18,25 L18,7" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M15.4,11.8 L18,7 L20.6,11.8" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="21" y="2.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <circle cx="18" cy="30" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="38" y="51.5" width="24" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Sigma\overline{F}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="284" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{mikä voima kaartaa rataa?}$</div></foreignObject>
  <foreignObject x="78" y="309" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{voimien summa}$</div></foreignObject>
  <rect x="78" y="334" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="337" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma F = ma_\text{n}$</div></foreignObject>
  <path d="M4,363.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,374)">
  <path d="M10,14 A44,44 0 0 1 49.5,50.5" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M8.5,28 A30,30 0 0 1 35.5,53" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="26" y="28" width="12" height="8" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M25,37 L15,47" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M20.4,45.3 L15,47 L16.7,41.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="6" y="30.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M38,35 L47,44" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M45.6,38.6 L47,44 L41.9,42.3" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="43" y="27.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="368" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kaarre tasaisella tiellä}$</div></foreignObject>
  <foreignObject x="78" y="393" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lepokitka kaartaa}$</div></foreignObject>
  <rect x="78" y="418" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="421" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F = mv^2/r$</div></foreignObject>
  <path d="M4,447.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,458)">
  <circle cx="14" cy="30" r="10" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="52" cy="30" r="5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="8" y="23.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$M$</div></foreignObject>
  <foreignObject x="47" y="35.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M26,30 L34,30" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M30.1,27.8 L34,30 L30.1,32.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M46,30 L38,30" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M41.9,32.2 L38,30 L41.9,27.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="21" y="12.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_\text{g}$</div></foreignObject>
  <path d="M14,54 H52 M14,50 v8 M52,50 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="29" y="39.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$r$</div></foreignObject>
  </g>
  <foreignObject x="78" y="452" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kaksi kappaletta vetää toisiaan}$</div></foreignObject>
  <foreignObject x="78" y="477" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{gravitaatiolaki}$</div></foreignObject>
  <rect x="78" y="502" width="170" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="505" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\text{g} = \gamma Mm/r^2$</div></foreignObject>
  <path d="M4,531.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,542)">
  <circle cx="32" cy="49" r="14" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="17" y="46.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$M$</div></foreignObject>
  <rect x="26" y="10" width="12" height="8" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="27" y="-2.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M32,19 L32,36" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M34.6,31.2 L32,36 L29.4,31.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="37" y="19.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}$</div></foreignObject>
  <path d="M32,49 H46" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <foreignObject x="36" y="35.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$r$</div></foreignObject>
  </g>
  <foreignObject x="78" y="536" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{putoamiskiihtyvyys kysytään}$</div></foreignObject>
  <foreignObject x="78" y="561" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{paino on gravitaatiota}$</div></foreignObject>
  <rect x="78" y="586" width="170" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="589" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$mg = \gamma Mm/r^2$</div></foreignObject>
  <path d="M4,615.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,626)">
  <circle cx="26" cy="34" r="8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="20" y="27.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$M$</div></foreignObject>
  <path d="M46,34 a20,20 0 1 0 -40,0 a20,20 0 1 0 40,0" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="42" y="30" width="8" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M42,34 L36,34" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M39.9,36.2 L36,34 L39.9,31.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="29" y="40.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_\text{g}$</div></foreignObject>
  <path d="M46,28 L46,10" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M43.4,14.8 L46,10 L48.6,14.8" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="49" y="5.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="620" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{satelliitti kiertää}$</div></foreignObject>
  <foreignObject x="78" y="645" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{gravitaatio kääntää rataa}$</div></foreignObject>
  <rect x="78" y="670" width="200" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="673" width="192" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\gamma Mm/r^2 = mv^2/r$</div></foreignObject>
  <path d="M4,699.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-2" viewBox="0 0 702 368" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Piirrä ensin voimakuvio ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin alla on tilannekuva. Tanko pysyy paikallaan: myös momenttien summa on nolla. Kuvassa lankku lepää tukipisteen päällä, painot G yksi ja G kaksi vaikuttavat kappaleisiin ja etäisyydet tukipisteestä r yksi ja r kaksi on merkitty. Ympyrärata: normaalikiihtyvyys on v toiseen jaettuna r:llä. Kuvassa kappale kiertää ympyrärataa, nopeus v on radan tangentin suuntainen ja normaalikiihtyvyys a n osoittaa kohti keskipistettä. Kulmanopeus annettu: ratanopeus on omega kertaa r. Kuvassa kappale kiertää kulmanopeudella omega etäisyydellä r keskipisteestä ja ratanopeus v on radan tangentin suuntainen. Mikä voima kaartaa rataa: voimien summa on massa kertaa normaalikiihtyvyys. Kuvassa kappale kiertää narun varassa ja narun voima T kaartaa rataa kohti keskipistettä. Kaarre tasaisella tiellä: lepokitka kaartaa, ja kitkavoima on m v toiseen per r. Kuvassa auto ajaa kaarretta ylhäältä päin ja kitkavoima F osoittaa kaarteen keskipisteen suuntaan. Kaksi kappaletta vetää toisiaan: gravitaatiolaki, F g on gamma M m per r toiseen. Kuvassa kaksi kappaletta, massat M ja m, ovat etäisyydellä r toisistaan ja vetävät toisiaan puoleensa. Putoamiskiihtyvyys kysytään: paino on gravitaatiota, m g on gamma M m per r toiseen. Kuvassa kappale on planeetan pinnalla ja siihen vaikuttaa paino G kohti planeetan keskipistettä. Satelliitti kiertää: gravitaatio kaartaa rataa, gamma M m per r toiseen on m v toiseen per r. Kuvassa satelliitti kiertää planeettaa M ympyräradalla, nopeus v on radan tangentin suuntainen ja gravitaatio osoittaa planeettaan." class="fig-rows2" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="223" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="233" y="4" width="465" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{voimakuvio ensin, sitten tunnusmerkki}$</div></foreignObject>
  <path d="M4,29.5 h694" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,40)">
  <rect x="4" y="32" width="56" height="5" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M32,37 L24,48 L40,48 Z" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <rect x="8" y="23" width="16" height="9" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="48" y="26" width="8" height="6" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M16,27 L16,46" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M18.6,41.2 L16,46 L13.4,41.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="7" y="5.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}_1$</div></foreignObject>
  <path d="M52,29 L52,40" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M54.6,35.2 L52,40 L49.4,35.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="43" y="10.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}_2$</div></foreignObject>
  <path d="M16,32 V58 M13,32 h6 M13,58 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,52 V58 M29,52 h6 M29,58 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="18" y="45.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$r_1$</div></foreignObject>
  <foreignObject x="36" y="45.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$r_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="48" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{tanko pysyy paikallaan}$</div></foreignObject>
  <foreignObject x="78" y="73" width="143" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{myös momentit}$</div></foreignObject>
  <rect x="229" y="71" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="233" y="74" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma M = 0$</div></foreignObject>
  <path d="M4,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,40)">
  <path d="M48,36 a20,20 0 1 0 -40,0 a20,20 0 1 0 40,0" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="28" cy="36" r="1.8" fill="#1a4b2e"/>
  <path d="M41,20.5 L51.5,29.5" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M49.6,24.6 L51.5,29.5 L46.2,28.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="51" y="18.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M41,20.5 L32.5,30.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M37.6,28.6 L32.5,30.5 L33.6,25.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="14" y="17.5" width="20" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{a}_\text{n}$</div></foreignObject>
  <circle cx="41" cy="20.5" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  </g>
  <foreignObject x="436" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{ympyrärata}$</div></foreignObject>
  <foreignObject x="436" y="59" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{normaalikiihtyvyys}$</div></foreignObject>
  <rect x="436" y="84" width="116" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="87" width="108" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$a_\text{n} = v^2/r$</div></foreignObject>
  <path d="M362,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,124)">
  <path d="M46,36 a20,20 0 1 0 -40,0 a20,20 0 1 0 40,0" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M26,36 L43.5,26" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="26" cy="36" r="1.8" fill="#1a4b2e"/>
  <path d="M35,36 A9,9 0 0 0 34,31.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="38" y="33.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\omega$</div></foreignObject>
  <foreignObject x="27" y="15.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$r$</div></foreignObject>
  <path d="M43.5,26 L50.5,38" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M50.2,32.6 L50.5,38 L45.6,35.3" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="43.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <circle cx="43.5" cy="26" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  </g>
  <foreignObject x="78" y="132" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kulmanopeus annettu}$</div></foreignObject>
  <foreignObject x="78" y="157" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{ratanopeus}$</div></foreignObject>
  <rect x="210" y="155" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="214" y="158" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$v = \omega r$</div></foreignObject>
  <path d="M4,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,124)">
  <path d="M58,30 a20,20 0 1 0 -40,0 a20,20 0 1 0 40,0" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M18,30 H38" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="38" cy="30" r="1.8" fill="#1a4b2e"/>
  <path d="M22,30 L38,30" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M33.2,27.4 L38,30 L33.2,32.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="24" y="34.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{T}$</div></foreignObject>
  <path d="M18,25 L18,7" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M15.4,11.8 L18,7 L20.6,11.8" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="21" y="2.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <circle cx="18" cy="30" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="38" y="51.5" width="24" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Sigma\overline{F}$</div></foreignObject>
  </g>
  <foreignObject x="436" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{mikä voima kaartaa rataa?}$</div></foreignObject>
  <foreignObject x="436" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{voimien summa}$</div></foreignObject>
  <rect x="436" y="168" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="171" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma F = ma_\text{n}$</div></foreignObject>
  <path d="M362,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,208)">
  <path d="M10,14 A44,44 0 0 1 49.5,50.5" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M8.5,28 A30,30 0 0 1 35.5,53" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="26" y="28" width="12" height="8" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M25,37 L15,47" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M20.4,45.3 L15,47 L16.7,41.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="6" y="30.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M38,35 L47,44" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M45.6,38.6 L47,44 L41.9,42.3" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="43" y="27.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="202" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kaarre tasaisella tiellä}$</div></foreignObject>
  <foreignObject x="78" y="227" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lepokitka kaartaa}$</div></foreignObject>
  <rect x="78" y="252" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="255" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F = mv^2/r$</div></foreignObject>
  <path d="M4,281.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,208)">
  <circle cx="14" cy="30" r="10" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="52" cy="30" r="5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="8" y="23.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$M$</div></foreignObject>
  <foreignObject x="47" y="35.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M26,30 L34,30" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M30.1,27.8 L34,30 L30.1,32.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M46,30 L38,30" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M41.9,32.2 L38,30 L41.9,27.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="21" y="12.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_\text{g}$</div></foreignObject>
  <path d="M14,54 H52 M14,50 v8 M52,50 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="29" y="39.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$r$</div></foreignObject>
  </g>
  <foreignObject x="436" y="202" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kaksi kappaletta vetää toisiaan}$</div></foreignObject>
  <foreignObject x="436" y="227" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{gravitaatiolaki}$</div></foreignObject>
  <rect x="436" y="252" width="170" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="255" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\text{g} = \gamma Mm/r^2$</div></foreignObject>
  <path d="M362,281.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,292)">
  <circle cx="32" cy="49" r="14" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="17" y="46.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$M$</div></foreignObject>
  <rect x="26" y="10" width="12" height="8" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="27" y="-2.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M32,19 L32,36" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M34.6,31.2 L32,36 L29.4,31.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="37" y="19.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}$</div></foreignObject>
  <path d="M32,49 H46" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <foreignObject x="36" y="35.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$r$</div></foreignObject>
  </g>
  <foreignObject x="78" y="286" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{putoamiskiihtyvyys kysytään}$</div></foreignObject>
  <foreignObject x="78" y="311" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{paino on gravitaatiota}$</div></foreignObject>
  <rect x="78" y="336" width="170" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="339" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$mg = \gamma Mm/r^2$</div></foreignObject>
  <path d="M4,365.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,292)">
  <circle cx="26" cy="34" r="8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="20" y="27.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$M$</div></foreignObject>
  <path d="M46,34 a20,20 0 1 0 -40,0 a20,20 0 1 0 40,0" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="42" y="30" width="8" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M42,34 L36,34" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M39.9,36.2 L36,34 L39.9,31.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="29" y="40.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_\text{g}$</div></foreignObject>
  <path d="M46,28 L46,10" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M43.4,14.8 L46,10 L48.6,14.8" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="49" y="5.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="436" y="286" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{satelliitti kiertää}$</div></foreignObject>
  <foreignObject x="436" y="311" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{gravitaatio kääntää rataa}$</div></foreignObject>
  <rect x="436" y="336" width="200" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="339" width="192" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\gamma Mm/r^2 = mv^2/r$</div></foreignObject>
  <path d="M362,365.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-3" viewBox="0 0 1060 284" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Piirrä ensin voimakuvio ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin alla on tilannekuva. Tanko pysyy paikallaan: myös momenttien summa on nolla. Kuvassa lankku lepää tukipisteen päällä, painot G yksi ja G kaksi vaikuttavat kappaleisiin ja etäisyydet tukipisteestä r yksi ja r kaksi on merkitty. Ympyrärata: normaalikiihtyvyys on v toiseen jaettuna r:llä. Kuvassa kappale kiertää ympyrärataa, nopeus v on radan tangentin suuntainen ja normaalikiihtyvyys a n osoittaa kohti keskipistettä. Kulmanopeus annettu: ratanopeus on omega kertaa r. Kuvassa kappale kiertää kulmanopeudella omega etäisyydellä r keskipisteestä ja ratanopeus v on radan tangentin suuntainen. Mikä voima kaartaa rataa: voimien summa on massa kertaa normaalikiihtyvyys. Kuvassa kappale kiertää narun varassa ja narun voima T kaartaa rataa kohti keskipistettä. Kaarre tasaisella tiellä: lepokitka kaartaa, ja kitkavoima on m v toiseen per r. Kuvassa auto ajaa kaarretta ylhäältä päin ja kitkavoima F osoittaa kaarteen keskipisteen suuntaan. Kaksi kappaletta vetää toisiaan: gravitaatiolaki, F g on gamma M m per r toiseen. Kuvassa kaksi kappaletta, massat M ja m, ovat etäisyydellä r toisistaan ja vetävät toisiaan puoleensa. Putoamiskiihtyvyys kysytään: paino on gravitaatiota, m g on gamma M m per r toiseen. Kuvassa kappale on planeetan pinnalla ja siihen vaikuttaa paino G kohti planeetan keskipistettä. Satelliitti kiertää: gravitaatio kaartaa rataa, gamma M m per r toiseen on m v toiseen per r. Kuvassa satelliitti kiertää planeettaa M ympyräradalla, nopeus v on radan tangentin suuntainen ja gravitaatio osoittaa planeettaan." class="fig-rows3" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="223" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="233" y="4" width="823" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{voimakuvio ensin, sitten tunnusmerkki}$</div></foreignObject>
  <path d="M4,29.5 h1052" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,40)">
  <rect x="4" y="32" width="56" height="5" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M32,37 L24,48 L40,48 Z" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <rect x="8" y="23" width="16" height="9" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="48" y="26" width="8" height="6" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M16,27 L16,46" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M18.6,41.2 L16,46 L13.4,41.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="7" y="5.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}_1$</div></foreignObject>
  <path d="M52,29 L52,40" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M54.6,35.2 L52,40 L49.4,35.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="43" y="10.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}_2$</div></foreignObject>
  <path d="M16,32 V58 M13,32 h6 M13,58 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,52 V58 M29,52 h6 M29,58 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="18" y="45.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$r_1$</div></foreignObject>
  <foreignObject x="36" y="45.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$r_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="48" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{tanko pysyy paikallaan}$</div></foreignObject>
  <foreignObject x="78" y="73" width="143" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{myös momentit}$</div></foreignObject>
  <rect x="229" y="71" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="233" y="74" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma M = 0$</div></foreignObject>
  <path d="M4,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,40)">
  <path d="M48,36 a20,20 0 1 0 -40,0 a20,20 0 1 0 40,0" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="28" cy="36" r="1.8" fill="#1a4b2e"/>
  <path d="M41,20.5 L51.5,29.5" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M49.6,24.6 L51.5,29.5 L46.2,28.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="51" y="18.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M41,20.5 L32.5,30.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M37.6,28.6 L32.5,30.5 L33.6,25.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="14" y="17.5" width="20" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{a}_\text{n}$</div></foreignObject>
  <circle cx="41" cy="20.5" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  </g>
  <foreignObject x="436" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{ympyrärata}$</div></foreignObject>
  <foreignObject x="436" y="59" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{normaalikiihtyvyys}$</div></foreignObject>
  <rect x="436" y="84" width="116" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="87" width="108" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$a_\text{n} = v^2/r$</div></foreignObject>
  <path d="M362,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,40)">
  <path d="M46,36 a20,20 0 1 0 -40,0 a20,20 0 1 0 40,0" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M26,36 L43.5,26" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="26" cy="36" r="1.8" fill="#1a4b2e"/>
  <path d="M35,36 A9,9 0 0 0 34,31.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="38" y="33.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\omega$</div></foreignObject>
  <foreignObject x="27" y="15.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$r$</div></foreignObject>
  <path d="M43.5,26 L50.5,38" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M50.2,32.6 L50.5,38 L45.6,35.3" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="43.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <circle cx="43.5" cy="26" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  </g>
  <foreignObject x="794" y="48" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kulmanopeus annettu}$</div></foreignObject>
  <foreignObject x="794" y="73" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{ratanopeus}$</div></foreignObject>
  <rect x="926" y="71" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="930" y="74" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$v = \omega r$</div></foreignObject>
  <path d="M720,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,124)">
  <path d="M58,30 a20,20 0 1 0 -40,0 a20,20 0 1 0 40,0" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M18,30 H38" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="38" cy="30" r="1.8" fill="#1a4b2e"/>
  <path d="M22,30 L38,30" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M33.2,27.4 L38,30 L33.2,32.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="24" y="34.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{T}$</div></foreignObject>
  <path d="M18,25 L18,7" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M15.4,11.8 L18,7 L20.6,11.8" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="21" y="2.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <circle cx="18" cy="30" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="38" y="51.5" width="24" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Sigma\overline{F}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{mikä voima kaartaa rataa?}$</div></foreignObject>
  <foreignObject x="78" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{voimien summa}$</div></foreignObject>
  <rect x="78" y="168" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="171" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma F = ma_\text{n}$</div></foreignObject>
  <path d="M4,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,124)">
  <path d="M10,14 A44,44 0 0 1 49.5,50.5" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M8.5,28 A30,30 0 0 1 35.5,53" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="26" y="28" width="12" height="8" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M25,37 L15,47" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M20.4,45.3 L15,47 L16.7,41.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="6" y="30.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M38,35 L47,44" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M45.6,38.6 L47,44 L41.9,42.3" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="43" y="27.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="436" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kaarre tasaisella tiellä}$</div></foreignObject>
  <foreignObject x="436" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lepokitka kaartaa}$</div></foreignObject>
  <rect x="436" y="168" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="171" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F = mv^2/r$</div></foreignObject>
  <path d="M362,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,124)">
  <circle cx="14" cy="30" r="10" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="52" cy="30" r="5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="8" y="23.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$M$</div></foreignObject>
  <foreignObject x="47" y="35.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M26,30 L34,30" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M30.1,27.8 L34,30 L30.1,32.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M46,30 L38,30" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M41.9,32.2 L38,30 L41.9,27.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="21" y="12.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_\text{g}$</div></foreignObject>
  <path d="M14,54 H52 M14,50 v8 M52,50 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="29" y="39.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$r$</div></foreignObject>
  </g>
  <foreignObject x="794" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kaksi kappaletta vetää toisiaan}$</div></foreignObject>
  <foreignObject x="794" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{gravitaatiolaki}$</div></foreignObject>
  <rect x="794" y="168" width="170" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="171" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\text{g} = \gamma Mm/r^2$</div></foreignObject>
  <path d="M720,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,208)">
  <circle cx="32" cy="49" r="14" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="17" y="46.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$M$</div></foreignObject>
  <rect x="26" y="10" width="12" height="8" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="27" y="-2.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M32,19 L32,36" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M34.6,31.2 L32,36 L29.4,31.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="37" y="19.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}$</div></foreignObject>
  <path d="M32,49 H46" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <foreignObject x="36" y="35.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$r$</div></foreignObject>
  </g>
  <foreignObject x="78" y="202" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{putoamiskiihtyvyys kysytään}$</div></foreignObject>
  <foreignObject x="78" y="227" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{paino on gravitaatiota}$</div></foreignObject>
  <rect x="78" y="252" width="170" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="255" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$mg = \gamma Mm/r^2$</div></foreignObject>
  <path d="M4,281.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,208)">
  <circle cx="26" cy="34" r="8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="20" y="27.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$M$</div></foreignObject>
  <path d="M46,34 a20,20 0 1 0 -40,0 a20,20 0 1 0 40,0" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="42" y="30" width="8" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M42,34 L36,34" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M39.9,36.2 L36,34 L39.9,31.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="29" y="40.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_\text{g}$</div></foreignObject>
  <path d="M46,28 L46,10" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M43.4,14.8 L46,10 L48.6,14.8" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="49" y="5.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="436" y="202" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{satelliitti kiertää}$</div></foreignObject>
  <foreignObject x="436" y="227" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{gravitaatio kääntää rataa}$</div></foreignObject>
  <rect x="436" y="252" width="200" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="255" width="192" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\gamma Mm/r^2 = mv^2/r$</div></foreignObject>
  <path d="M362,281.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>

Alun kysymys ratkeaa samalla tavalla. Satelliittiin vaikuttaa vain Maan gravitaatiovoima. Se antaa satelliitille normaalikiihtyvyyden eli kiihtyvyyden kohti radan keskipistettä. Mitä kauempana satelliitti kiertää, sitä pidempi on sen kiertoaika. Geostationaarinen rata on päiväntasaajan yläpuolella. Se on juuri sillä etäisyydellä, jolla kiertoaika on sama kuin Maan pyörähdysaika $23\,\text{h}\;56\,\text{min}$. Kiertoajasta saadaan radan säteeksi $r \approx 42\,200\,\text{km}$. Se on noin $35\,800\,\text{km}$ maanpinnan yläpuolella. Ratanopeudeksi saadaan $v = \tfrac{2\pi r}{T} \approx 3{,}07\,\text{km/s}$. Satelliitti ja antenni kiertävät Maan akselin ympäri samassa ajassa ja samaan suuntaan. Siksi satelliitti näyttää pysyvän paikallaan, kun sitä katsotaan antennista.

<svg data-fig="geo" viewBox="0 0 600 600" role="img" aria-label="Kaavakuva pohjoisnavan suunnasta. Säteet ovat mittakaavassa. Keskellä on Maa. Maan ympäri kulkee katkoviivana geostationaarinen rata. Radan säde r on noin 42 200 km eli noin 6,6 Maan sädettä. Maa pyörii ja satelliitti kiertää samaan suuntaan, vastapäivään. Kumpikin tekee kierroksen ajassa T = 23 h 56 min. Satelliitin sininen nopeusnuoli on radan tangentin suuntainen. Punainen gravitaatiovoiman nuoli osoittaa Maan keskipisteeseen. Maan pinnalla on antennin paikka. Antennista kulkee katkoviiva satelliittiin. Kuuden tunnin kuluttua antenni ja satelliitti ovat kumpikin kiertyneet neljänneskierroksen. Uusi näkösuora on piirretty himmeästi. Se on sama viiva kiertyneenä." style="max-width:100%;font-size:26px">
  <image href="pics/fy9/fy9-ympyraliike-geo.webp" x="0" y="0" width="600" height="600" preserveAspectRatio="none"/>
  <foreignObject x="166.5" y="57.5" width="35" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:26px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <foreignObject x="297.5" y="155" width="35" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:26px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <foreignObject x="326" y="243.5" width="103" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:26px">$\text{antenni}$</div></foreignObject>
  <foreignObject x="78" y="262.5" width="157" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:26px;color:#6b7480">$\text{6 h myöhemmin}$</div></foreignObject>
  <foreignObject x="416" y="414.5" width="103" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:26px"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$r \approx 6{,}6\,R$</span></div></foreignObject>
  <foreignObject x="208" y="10.5" width="184" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:26px">$T = 23\,\text{h}\;56\,\text{min}$</div></foreignObject>
  <foreignObject x="161" y="564.5" width="278" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:26px;color:#6b7480">$\text{radan säde } r \approx 42\,200\,\text{km}$</div></foreignObject>
</svg>

## Kaava: Tasapaino, ympyräliike ja gravitaatio

### Momentti ja tasapaino

```kaavat
voiman momentti :: M = Fr
\Sigma\overline{F} = \overline{0}
\Sigma M = 0
```

Kaavoissa $M$ on voiman momentti ($\text{Nm}$), $F$ on voiman suuruus ($\text{N}$) ja $r$ on voiman varsi ($\text{m}$). Voiman varsi on kiertoakselin kohtisuora etäisyys voiman vaikutussuorasta. Vaikutussuora on suora viiva, jonka suuntaan voima vaikuttaa.

Joskus voima on kulmassa $\alpha$ sen suoran kanssa, joka kulkee akselista vaikutuskohtaan. Jos vaikutuskohta on etäisyydellä $d$, varsi on $r = d\sin\alpha$. Momentti, joka kiertää vastapäivään, on positiivinen.

Kun kappale on levossa, momenttiehto pätee minkä tahansa pisteen suhteen. Siksi momenttipisteeksi kannattaa valita se kohta, jossa tuntematon voima vaikuttaa. Paino vaikuttaa painopisteessä.

<svg data-fig="tilanteet" viewBox="0 0 380 690" role="img" aria-label="Kolme voimakuviota allekkain. Ylimpänä on tasa-aineinen lankku levossa kahden tuen päällä. Lankku on piirretty suorakulmiona. Paino G lähtee keskipisteestä alas. Tukivoimat N 1 ja N 2 lähtevät alapinnasta ylös. Tuki 2 on lähempänä keskipistettä. Sen tukivoima on kaksi kertaa niin pitkä kuin N 1. Yhdessä tukivoimat ovat yhtä pitkät kuin paino. Ehdot: voimien summa on nolla, ja momenttien summa on nolla. Keskellä on auto nyppylän huipulla suorakulmiona. Paino G osoittaa alas ja tukivoima N ylös. Tukivoima on painoa lyhyempi. Auton vieressä on sininen nopeusnuoli eteenpäin. Siinä on myös oranssi kiihtyvyysnuoli alas kohti kaaren keskipistettä. Ehto: G miinus N on m v toiseen jaettuna r:llä. Alimpana on satelliitti suorakulmiona. Ainoa voima on Maan gravitaatiovoima F. Se osoittaa alas kohti Maan keskipistettä. Vieressä on nopeusnuoli eteenpäin ja kiihtyvyysnuoli alas. Ehto: gravitaatiovoima on m v toiseen jaettuna r:llä." style="max-width:100%;font-size:20px">
  <image href="pics/fy9/fy9-ympyraliike-tilanteet.webp" x="0" y="0" width="380" height="679.2" preserveAspectRatio="none"/>
  <foreignObject x="12" y="8" width="271" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px">$\text{lankku levossa: } \Sigma\overline{F} = \overline{0},\ \Sigma M = 0$</div></foreignObject>
  <foreignObject x="157.5" y="194" width="29" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <foreignObject x="90.5" y="65" width="39" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#c92a2a">$\overline{N}_{1}$</div></foreignObject>
  <foreignObject x="234.5" y="45" width="39" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#c92a2a">$\overline{N}_{2}$</div></foreignObject>
  <foreignObject x="12" y="232" width="237" height="48" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px">$\text{nyppylän huippu: } G - N = m\dfrac{v^2}{r}$</div></foreignObject>
  <foreignObject x="291.5" y="330" width="29" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <foreignObject x="269.5" y="398" width="29" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#e8590c">$\overline{a}$</div></foreignObject>
  <foreignObject x="115.5" y="430" width="29" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <foreignObject x="161.5" y="304" width="29" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#c92a2a">$\overline{N}$</div></foreignObject>
  <foreignObject x="12" y="466" width="195" height="48" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px">$\text{satelliitti: } \gamma\dfrac{Mm}{r^2} = m\dfrac{v^2}{r}$</div></foreignObject>
  <foreignObject x="265.5" y="550" width="29" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <foreignObject x="243.5" y="612" width="29" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#e8590c">$\overline{a}$</div></foreignObject>
  <foreignObject x="115.5" y="620" width="29" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <foreignObject x="308.5" y="634" width="39" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#6b7480">$\text{Maa}$</div></foreignObject>
</svg>

### Tasainen ympyräliike

```kaavat
ratanopeus :: v = \omega r
normaalikiihtyvyys :: a_\text{n} = \frac{v^2}{r} = \omega^2 r
```

Kaavoissa $v$ on ratanopeus ($\text{m/s}$), $r$ on radan säde ($\text{m}$), $\omega = \tfrac{2\pi}{T} = 2\pi f$ on kulmanopeus ($\text{rad/s}$), $T$ on kierrosaika ($\text{s}$) ja $f = \tfrac{1}{T}$ on kierrostaajuus ($\tfrac{1}{\text{s}}$). Siksi $v = \tfrac{2\pi r}{T} = 2\pi r f$. Lisäksi $a_\text{n}$ on normaalikiihtyvyys ($\text{m/s}^2$).

```pysahdy
Mihin suuntaan nopeus osoittaa tasaisessa ympyräliikkeessä ja mihin normaalikiihtyvyys osoittaa?
---
Nopeus on radan tangentin suuntainen. Normaalikiihtyvyys osoittaa radan keskipisteeseen.
```

Tasaisessa ympyräliikkeessä vauhti on vakio eli pysyy samana. Nopeus on radan tangentin suuntainen. Normaalikiihtyvyys osoittaa radan keskipisteeseen.

Newtonin 2. lain mukaan kokonaisvoima $\Sigma F$ ($\text{N}$) antaa kappaleelle normaalikiihtyvyyden. Siksi kokonaisvoima osoittaa keskipisteeseen. Normaalikiihtyvyys $a_\text{n} = \tfrac{v^2}{r}$ pätee joka hetki myös silloin, kun vauhti muuttuu. Esimerkki on pystysuora ympyrä, jossa ei ole kitkaa eikä vetoa. Radan ylimmässä ja alimmassa kohdassa ei ole tangentin suuntaista voimaa. Siellä kokonaisvoima osoittaa kokonaan keskipisteeseen.

Liikeyhtälössä keskipisteeseen osoittavat voimat ovat positiivisia. Ratatasoa vastaan kohtisuorassa suunnassa voimien summa on nolla.

```johda
Kappaleen massa on $m$. Se on tasaisessa ympyräliikkeessä vauhdilla $v$, ja radan säde on $r$. Johda kappaleeseen vaikuttava kokonaisvoima $\Sigma F$. Käytä Newtonin 2. lakia ja normaalikiihtyvyyttä.
---
Newtonin 2. laki $\Sigma\overline{F} = m\overline{a}$ pätee myös ympyräliikkeessä. Tasaisessa ympyräliikkeessä kiihtyvyys on normaalikiihtyvyys $a_\text{n} = \tfrac{v^2}{r}$. Se osoittaa radan keskipisteeseen. Siksi myös kokonaisvoima osoittaa keskipisteeseen. Sen suuruus on

$$\Sigma F = ma_\text{n} = m\frac{v^2}{r}$$
```

<svg data-fig="kaarre" viewBox="0 0 380 280" role="img" aria-label="Voimakuvio, ei lukuarvoja. Auto on vaakasuoran tien kaarteessa, ja se on piirretty takaa katsottuna suorakulmiona. Kaarteen keskipiste on vasemmalla. Paino G lähtee keskipisteestä alas. Yhtä pitkä tukivoima N lähtee tien pinnasta ylös. Tien pinta on katkoviiva. Kitkavoima F myy lähtee auton vasemmasta alakulmasta vasemmalle. Se on tien suuntainen ja osoittaa kohti kaarteen keskipistettä. Auton vieressä on oranssi kiihtyvyysnuoli. Se osoittaa vasemmalle kohti keskipistettä. Nopeus on poispäin katsojasta. Se on piirretty ympyränä, jonka sisällä on risti." style="max-width:100%;font-size:20px">
  <line x1="16" y1="206" x2="364" y2="206" stroke="#6b7480" stroke-width="2" stroke-linecap="butt" stroke-dasharray="8 6"/>
  <foreignObject x="12" y="23" width="186" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px;color:#6b7480">$\leftarrow \text{kaarteen keskipiste}$</div></foreignObject>
  <line x1="119" y1="142" x2="51" y2="142" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M62,135.5 L49,142 L62,148.5" fill="none" stroke="#e8590c" stroke-width="2.5" stroke-linejoin="round"/>
  <foreignObject x="32.5" y="108" width="29" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#e8590c">$\overline{a}$</div></foreignObject>
  <rect x="135" y="130" width="130" height="76" fill="#f6f1e6" stroke="#1f2933" stroke-width="2.5"/>
  <line x1="200" y1="168" x2="200" y2="231" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M200,248 L192,230 L208,230 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="165.5" y="240" width="29" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="232" y1="206" x2="232" y2="143" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M232,126 L240,144 L224,144 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="237.5" y="100" width="29" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#c92a2a">$\overline{N}$</div></foreignObject>
  <line x1="135" y1="206" x2="94" y2="206" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M77,206 L95,198 L95,214 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="55.5" y="218" width="39" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#c92a2a">$\overline{F}_{\mu}$</div></foreignObject>
  <circle cx="305" cy="148" r="13" fill="#ffffff" stroke="#1971c2" stroke-width="2.5"/>
  <line x1="296" y1="139" x2="314" y2="157" stroke="#1971c2" stroke-width="2.5" stroke-linecap="butt"/>
  <line x1="296" y1="157" x2="314" y2="139" stroke="#1971c2" stroke-width="2.5" stroke-linecap="butt"/>
  <foreignObject x="327" y="136" width="29" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px;color:#1971c2">$\overline{v}$</div></foreignObject>
</svg>

```johda
Auton massa on $m$. Auto ajaa vauhdilla $v$ vaakasuoran tien kaarteessa. Kaarteen säde on $r$. Tien kitka antaa autolle keskeisvoiman. Johda, kuinka suuri kitkavoima tarvitaan. Johda myös suurin vauhti, jolla auto vielä pysyy tiellä, kun lepokitkakerroin on $\mu_0$.
---
Kaarteessa autoon vaikuttaa kolme voimaa: paino $G = mg$, tien tukivoima $N$ ja tien kitkavoima $F_\mu$ (kuva). Pystysuunnassa kiihtyvyyttä ei ole. Siksi $N = mg$. Vaakasuunnassa ainoa voima on kitka. Siksi kitka on kokonaisvoima. Tasaisessa ympyräliikkeessä kokonaisvoima on $\Sigma F = m\tfrac{v^2}{r}$. Siksi

$$F_\mu = m\frac{v^2}{r}$$

Renkaat eivät liu'u sivuttain. Siksi kitka on lepokitkaa. Lepokitka on enintään $\mu_0 N = \mu_0 mg$. Auto pysyy tiellä, kun

$$m\frac{v^2}{r} \le \mu_0 mg \quad\Rightarrow\quad v \le \sqrt{\mu_0 g r}$$

Massa supistuu. Siksi suurin vauhti ei riipu auton massasta.
```

### Gravitaatio ja satelliitit

```kaavat
Newtonin gravitaatiolaki :: F_\text{g} = \gamma\frac{m_1 m_2}{r^2}
```

Kaavassa $$
\gamma = 6{,}674 \cdot 10^{-11}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2}
$$ on gravitaatiovakio, $F_\text{g}$ on gravitaatiovoiman suuruus ($\text{N}$), $m_1$ ja $m_2$ ovat kappaleiden massat ($\text{kg}$) ja $r$ on keskipisteiden välinen etäisyys ($\text{m}$).

```pysahdy
Miten gravitaatiovoiman suuruus muuttuu, kun kappaleiden keskipisteiden etäisyys $r$ kaksinkertaistuu?
---
Se pienenee neljäsosaan. $F_\text{g}$ on verrannollinen suureeseen $\tfrac{1}{r^2}$.
```

Gravitaatiolaki pätee pistemäisille kappaleille ja pallosymmetrisille kappaleille. Pallosymmetrisessä kappaleessa massa on jakautunut samalla tavalla joka suuntaan keskipisteestä, kuten Maassa.

Keskuskappale on se kappale, jota satelliitti kiertää. Sen massa on $M$ ($\text{kg}$). Gravitaatiokentän voimakkuus $g$ ($\text{m/s}^2$) on gravitaatiovoima massayksikköä kohti. Maan pinnalla se on putoamiskiihtyvyys.

```johda
Kappaleen massa on $m$. Se on etäisyydellä $r$ keskuskappaleen keskipisteestä. Keskuskappaleen massa on $M$. Johda gravitaatiokentän voimakkuus $g$ eli putoamiskiihtyvyys tällä etäisyydellä.
---
Newtonin gravitaatiolain mukaan kappaleeseen vaikuttaa gravitaatiovoima

$$F_\text{g} = \gamma\frac{Mm}{r^2}$$

Tämä voima on kappaleeseen vaikuttava painovoima $G = mg$. Keskuskappaleen pyörimistä ei oteta huomioon. Merkitse voimat yhtä suuriksi:

$$mg = \gamma\frac{Mm}{r^2}$$

Kappaleen massa $m$ supistuu:

$$g = \gamma\frac{M}{r^2}$$

Kentän voimakkuus ei riipu kappaleen massasta. Siksi kaikki kappaleet putoavat samalla kiihtyvyydellä. Ilmanvastus jätetään huomioimatta. Maan pinnalla $r = R$. Kauempana $g$ pienenee etäisyyden neliön mukaan.
```

Satelliitti kiertää keskuskappaletta ympyräradalla. Radan säde on $r$, ja ratanopeus on $v$ ($\text{m/s}$). Satelliittiin vaikuttaa vain gravitaatiovoima. Se antaa satelliitille normaalikiihtyvyyden. Maan satelliitille $r = R + h$, missä $R = 6371\,\text{km}$ ja $h$ on korkeus maanpinnasta. Kiertoaika on $T = \tfrac{2\pi r}{v}$.

```johda
Satelliitin massa on $m$. Se kiertää ympyräradalla keskuskappaletta, jonka massa on $M$. Radan säde on $r$. Johda satelliitin ratanopeus $v$.
---
Satelliittiin vaikuttaa vain gravitaatiovoima. Siksi gravitaatiovoima on kokonaisvoima, ja se osoittaa radan keskipisteeseen. Newtonin 2. lain mukaan se antaa satelliitille normaalikiihtyvyyden $a_\text{n} = \tfrac{v^2}{r}$. Kirjoita gravitaatiovoima Newtonin gravitaatiolain mukaan:

$$\gamma\frac{Mm}{r^2} = m\frac{v^2}{r}$$

Satelliitin massa $m$ supistuu. Kerro yhtälö säteellä $r$:

$$v^2 = \frac{\gamma M}{r}$$

Ratanopeus on positiivinen. Siksi

$$v = \sqrt{\frac{\gamma M}{r}}$$

Ratanopeus ei riipu satelliitin massasta. Mitä kauempana rata on, sitä pienempi ratanopeus on. Tulos pätee, kun keskuskappaleen massa on paljon suurempi kuin satelliitin massa. Silloin keskuskappale pysyy paikallaan.
```

## Yleisiä virheitä {Virheet}

- **Etäisyys varren paikalla.** Vinon voiman momentti on $Fd\sin\alpha$, ei $Fd$.
- **Kauempi tuki kantaa enemmän.** Asia on päinvastoin. Tuki, joka on lähempänä painopistettä, kantaa enemmän.
- **Keskipakoisvoima voimakuvioon.** Ulospäin vaikuttavaa voimaa ei ole. Keskeisvoima on todellisten voimien summa. Sitä ei piirretä omana nuolenaan.
- **Halkaisija ja kierrokset minuutissa.** Kaavaan sijoitetaan säde, ei halkaisija. Yksikkö $\tfrac{1}{\text{min}}$ muunnetaan: $1\,\text{min} = 60\,\text{s}$.
- **Korkeus säteen paikalla.** Radan säde mitataan Maan keskipisteestä: $r = R + h$.
- **Painottomuus on painovoiman puuttumista.** Tämä on väärin. Avaruusasemalla gravitaatio vaikuttaa. Asema ja astronautti kuitenkin putoavat vapaasti yhdessä. Siksi tukivoima on nolla.

## Kertaa tarvittaessa {Kertaa}

- Voiman varsi ja kiertosuunta: [*Momentti: voiman kiertävä vaikutus*](fy5-1.html). Tasapainoehdot ja painopiste: [*Kappaleen tasapaino: voimat ja momentit*](fy5-2.html).
- Kierrosaika ja ratanopeus: [*Ympyrärata: jaksonaika ja ratanopeus*](fy5-3.html). Normaalikiihtyvyys ja liikeyhtälö: [*Normaalikiihtyvyys ja ympyräliikkeen liikeyhtälö*](fy5-4.html).
- Gravitaatiolaki ja kentän voimakkuus: [*Kappaleiden välinen gravitaatiovoima*](fy5-5.html). Ratanopeus, kiertoaika ja painottomuus: [*Satelliitit ja planeetat ympyräradalla*](fy5-6.html).
