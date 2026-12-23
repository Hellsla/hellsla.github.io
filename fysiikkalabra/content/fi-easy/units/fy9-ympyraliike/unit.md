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

<svg data-fig="kartta" viewBox="0 0 380 1958" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Piirrä ensin voimakuvio ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin alla on tilannekuva. Tanko pysyy paikallaan: myös momenttien summa on nolla. Kuvassa lankku lepää tukipisteen päällä, painot G yksi ja G kaksi vaikuttavat kappaleisiin ja etäisyydet tukipisteestä r yksi ja r kaksi on merkitty. Ympyrärata: normaalikiihtyvyys on v toiseen jaettuna r:llä. Kuvassa kappale kiertää ympyrärataa, nopeus v on radan tangentin suuntainen ja normaalikiihtyvyys a n osoittaa kohti keskipistettä. Kulmanopeus annettu: ratanopeus on omega kertaa r. Kuvassa kappale kiertää kulmanopeudella omega etäisyydellä r keskipisteestä ja ratanopeus v on radan tangentin suuntainen. Mikä voima kaartaa rataa: voimien summa on massa kertaa normaalikiihtyvyys. Kuvassa kappale kiertää narun varassa ja narun voima T kaartaa rataa kohti keskipistettä. Kaarre tasaisella tiellä: lepokitka kaartaa, ja kitkavoima on m v toiseen per r. Kuvassa auto ajaa kaarretta ylhäältä päin ja kitkavoima F osoittaa kaarteen keskipisteen suuntaan. Kaksi kappaletta vetää toisiaan: gravitaatiolaki, F g on gamma M m per r toiseen. Kuvassa kaksi kappaletta, massat M ja m, ovat etäisyydellä r toisistaan ja vetävät toisiaan puoleensa. Putoamiskiihtyvyys kysytään: paino on gravitaatiota, m g on gamma M m per r toiseen. Kuvassa kappale on planeetan pinnalla ja siihen vaikuttaa paino G kohti planeetan keskipistettä. Satelliitti kiertää: gravitaatio kaartaa rataa, gamma M m per r toiseen on m v toiseen per r. Kuvassa satelliitti kiertää planeettaa M ympyräradalla, nopeus v on radan tangentin suuntainen ja gravitaatio osoittaa planeettaan." style="max-width:100%;font-size:21px">
  <line x1="14" y1="80" x2="14" y2="1831" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="8" y="8" width="364" height="72" rx="12" fill="#f1dfb5" stroke="#d9b26a" stroke-width="2.5"/>
  <foreignObject x="25" y="21.5" width="330" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:21px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="20" y="52" width="340" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$\text{voimakuvio ensin, sitten tunnusmerkki}$</div></foreignObject>
  <line x1="14" y1="202" x2="30" y2="202" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="98" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="108.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{tanko pysyy paikallaan}$</div></foreignObject>
  <line x1="40" y1="138" x2="362" y2="138" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="144" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{myös momentit}$</div></foreignObject>
  <rect x="262" y="142" width="100" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="266" y="145" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma M = 0$</div></foreignObject>
  <rect x="40" y="172" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,176) scale(1.6)">
  <rect x="10" y="30" width="124" height="6" rx="1" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <path d="M62,36 L50,54 L74,54 Z" fill="#a97a35" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <circle cx="62" cy="33" r="3.5" fill="#1f2933"/>
  <rect x="27" y="18" width="22" height="12" rx="2" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <rect x="103" y="18" width="14" height="12" rx="2" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <line x1="38" y1="24" x2="38" y2="43" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M38,50 L34.5,42 L41.5,42 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="8" y="39.5" width="25" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:11px;color:#c92a2a">$\overline{G}_1$</div></foreignObject>
  <line x1="110" y1="24" x2="110" y2="30" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M110,37 L106.5,29 L113.5,29 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="107.5" y="38.5" width="25" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{G}_2$</div></foreignObject>
  <line x1="38" y1="57" x2="62" y2="57" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="38" y1="53" x2="38" y2="61" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="62" y1="53" x2="62" y2="61" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="40.5" y="59.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#6b7480">$r_1$</div></foreignObject>
  <line x1="62" y1="57" x2="110" y2="57" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="62" y1="53" x2="62" y2="61" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="110" y1="53" x2="110" y2="61" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="76.5" y="59.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#6b7480">$r_2$</div></foreignObject>
  </g>
  <line x1="14" y1="424" x2="30" y2="424" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="320" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="330.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{ympyrärata}$</div></foreignObject>
  <line x1="40" y1="360" x2="362" y2="360" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="366" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{normaalikiihtyvyys}$</div></foreignObject>
  <rect x="246" y="364" width="116" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="250" y="367" width="108" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$a_\text{n} = v^2/r$</div></foreignObject>
  <rect x="40" y="394" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,398) scale(1.6)">
  <circle cx="58" cy="37" r="26" fill="none" stroke="#c9c2b2" stroke-width="1.8"/>
  <circle cx="58" cy="37" r="2" fill="#6b7480"/>
  <circle cx="78" cy="20.5" r="6" fill="#d9b26a" stroke="#a97a35" stroke-width="2"/>
  <line x1="78" y1="20.5" x2="96.5" y2="42.5" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="97" y1="43.5" x2="88.5" y2="40" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="97" y1="43.5" x2="95.5" y2="34" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="105" y="37.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <line x1="78" y1="20.5" x2="63.5" y2="32.5" stroke="#e8590c" stroke-width="2" stroke-linecap="butt"/>
  <line x1="62.5" y1="33" x2="66" y2="24.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="62.5" y1="33" x2="71.5" y2="31.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="30" y="29" width="25" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:11px;color:#e8590c">$\overline{a}_\text{n}$</div></foreignObject>
  <line x1="58" y1="37" x2="78" y2="20.5" stroke="#6b7480" stroke-width="1.2" stroke-linecap="butt" stroke-dasharray="3 3"/>
  <foreignObject x="45" y="44.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$r$</div></foreignObject>
  </g>
  <line x1="14" y1="646" x2="30" y2="646" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="542" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="552.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{kulmanopeus annettu}$</div></foreignObject>
  <line x1="40" y1="582" x2="362" y2="582" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="588" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{ratanopeus}$</div></foreignObject>
  <rect x="262" y="586" width="100" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="266" y="589" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$v = \omega r$</div></foreignObject>
  <rect x="40" y="616" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,620) scale(1.6)">
  <circle cx="54" cy="37" r="26" fill="none" stroke="#c9c2b2" stroke-width="1.8"/>
  <line x1="54" y1="37" x2="76.5" y2="24" stroke="#1f2933" stroke-width="1.8" stroke-linecap="butt"/>
  <circle cx="76.5" cy="24" r="5" fill="#d9b26a" stroke="#a97a35" stroke-width="2"/>
  <circle cx="54" cy="37" r="2" fill="#1f2933"/>
  <path d="M66,37 A12,12 0 0 0 64.5,31" fill="none" stroke="#1f2933" stroke-width="1.5" stroke-linejoin="round"/>
  <foreignObject x="76" y="32.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$\omega$</div></foreignObject>
  <foreignObject x="55" y="8.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$r$</div></foreignObject>
  <line x1="76.5" y1="24" x2="90" y2="47.5" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="90.5" y1="48" x2="82.5" y2="43.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="90.5" y1="48" x2="90.5" y2="39" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="94.5" y="46.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  </g>
  <line x1="14" y1="868" x2="30" y2="868" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="764" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="774.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{mikä voima kaartaa rataa?}$</div></foreignObject>
  <line x1="40" y1="804" x2="362" y2="804" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="810" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{voimien summa}$</div></foreignObject>
  <rect x="238" y="808" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="811" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma F = ma_\text{n}$</div></foreignObject>
  <rect x="40" y="838" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,842) scale(1.6)">
  <circle cx="58" cy="37" r="26" fill="none" stroke="#c9c2b2" stroke-width="1.8"/>
  <line x1="58" y1="37" x2="32" y2="37" stroke="#6b7480" stroke-width="1.2" stroke-linecap="butt" stroke-dasharray="3 3"/>
  <circle cx="58" cy="37" r="2" fill="#6b7480"/>
  <line x1="32" y1="37" x2="58" y2="37" stroke="#6b7480" stroke-width="1.2" stroke-linecap="butt"/>
  <circle cx="32" cy="37" r="6" fill="#d9b26a" stroke="#a97a35" stroke-width="2"/>
  <line x1="38" y1="37" x2="47" y2="37" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M54,37 L46,40.5 L46,33.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="38.5" y="42.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{T}$</div></foreignObject>
  <line x1="32" y1="31" x2="32" y2="14" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="32" y1="13" x2="36.5" y2="21" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="32" y1="13" x2="27.5" y2="21" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="40" y="8.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <foreignObject x="103" y="30.5" width="30" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\Sigma\overline{F}$</div></foreignObject>
  </g>
  <line x1="14" y1="1090" x2="30" y2="1090" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="986" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="996.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{kaarre tasaisella tiellä}$</div></foreignObject>
  <line x1="40" y1="1026" x2="362" y2="1026" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1032" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lepokitka kaartaa}$</div></foreignObject>
  <rect x="238" y="1030" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="1033" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F = mv^2/r$</div></foreignObject>
  <rect x="40" y="1060" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1064) scale(1.6)">
  <path d="M46.00000000000001,-1.0333209967908061 A52,52 0 0 1 71.21000315663483,34.97029476131962" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round"/>
  <path d="M39.0,11.091034656191333 A38,38 0 0 1 57.42269461446391,37.40136924865665" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round"/>
  <rect x="48" y="12" width="18" height="12" rx="3" fill="#adb5bd" stroke="#1f2933" stroke-width="2"/>
  <line x1="57" y1="18" x2="39" y2="27" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M33,30 L38.5,23.5 L41.5,30 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="15" y="17.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:11px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <line x1="63" y1="12" x2="86" y2="20" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="87" y1="20" x2="78" y2="22" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="87" y1="20" x2="80.5" y2="13.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="93" y="7.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  </g>
  <line x1="14" y1="1327" x2="30" y2="1327" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1208" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1218.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{kaksi kappaletta vetää toisiaan}$</div></foreignObject>
  <line x1="40" y1="1248" x2="362" y2="1248" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1254" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{gravitaatiolaki}$</div></foreignObject>
  <rect x="44" y="1280" width="170" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="1283" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\text{g} = \gamma Mm/r^2$</div></foreignObject>
  <rect x="40" y="1312" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1316) scale(1.6)">
  <circle cx="30" cy="37" r="16" fill="#cfe5f5" stroke="#1f2933" stroke-width="2"/>
  <circle cx="110" cy="37" r="8" fill="#d9b26a" stroke="#a97a35" stroke-width="2"/>
  <foreignObject x="26" y="30.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$M$</div></foreignObject>
  <foreignObject x="103" y="47.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$m$</div></foreignObject>
  <line x1="46" y1="37" x2="55" y2="37" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M62,37 L54,40.5 L54,33.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <line x1="102" y1="37" x2="93" y2="37" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M86,37 L94,33.5 L94,40.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="43" y="17.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{F}_\text{g}$</div></foreignObject>
  <line x1="30" y1="66" x2="110" y2="66" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="30" y1="62" x2="30" y2="70" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="110" y1="62" x2="110" y2="70" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="63" y="59.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$r$</div></foreignObject>
  </g>
  <line x1="14" y1="1579" x2="30" y2="1579" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1460" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1470.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{putoamiskiihtyvyys kysytään}$</div></foreignObject>
  <line x1="40" y1="1500" x2="362" y2="1500" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1506" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{paino on gravitaatiota}$</div></foreignObject>
  <rect x="44" y="1532" width="170" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="1535" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$mg = \gamma Mm/r^2$</div></foreignObject>
  <rect x="40" y="1564" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1568) scale(1.6)">
  <circle cx="72" cy="52" r="20" fill="#cfe5f5" stroke="#1f2933" stroke-width="2"/>
  <rect x="63" y="20" width="18" height="12" rx="2" fill="#d9b26a" stroke="#a97a35" stroke-width="2"/>
  <line x1="72" y1="26" x2="72" y2="39" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M72,46 L68.5,38 L75.5,38 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="80" y="33.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <foreignObject x="68" y="1.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$m$</div></foreignObject>
  <line x1="72" y1="52" x2="92" y2="52" stroke="#6b7480" stroke-width="1.2" stroke-linecap="butt" stroke-dasharray="3 3"/>
  <foreignObject x="80" y="54.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$r$</div></foreignObject>
  <foreignObject x="52" y="55.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$M$</div></foreignObject>
  </g>
  <line x1="14" y1="1831" x2="30" y2="1831" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1712" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1722.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{satelliitti kiertää}$</div></foreignObject>
  <line x1="40" y1="1752" x2="362" y2="1752" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1758" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{gravitaatio kääntää rataa}$</div></foreignObject>
  <rect x="44" y="1784" width="200" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="1787" width="192" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\gamma Mm/r^2 = mv^2/r$</div></foreignObject>
  <rect x="40" y="1816" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1820) scale(1.6)">
  <circle cx="72" cy="37" r="11" fill="#cfe5f5" stroke="#1f2933" stroke-width="2"/>
  <circle cx="72" cy="37" r="28" fill="none" stroke="#c9c2b2" stroke-width="1.8"/>
  <rect x="96" y="32" width="10" height="10" rx="1" fill="#adb5bd" stroke="#1f2933" stroke-width="2"/>
  <line x1="96" y1="37" x2="91" y2="37" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M84,37 L92,33.5 L92,40.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="79" y="43.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{F}_\text{g}$</div></foreignObject>
  <line x1="101" y1="31" x2="101" y2="13" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="101" y1="12" x2="105.5" y2="20" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="101" y1="12" x2="96.5" y2="20" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="108" y="9.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <foreignObject x="68" y="30.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$M$</div></foreignObject>
  </g>
</svg>

Alun kysymys ratkeaa samalla tavalla. Satelliittiin vaikuttaa vain Maan gravitaatiovoima. Se antaa satelliitille normaalikiihtyvyyden eli kiihtyvyyden kohti radan keskipistettä. Mitä kauempana satelliitti kiertää, sitä pidempi on sen kiertoaika. Geostationaarinen rata on päiväntasaajan yläpuolella. Se on juuri sillä etäisyydellä, jolla kiertoaika on sama kuin Maan pyörähdysaika $23\,\text{h}\;56\,\text{min}$. Kiertoajasta saadaan radan säteeksi $r \approx 42\,200\,\text{km}$. Se on noin $35\,800\,\text{km}$ maanpinnan yläpuolella. Ratanopeudeksi saadaan $v = \tfrac{2\pi r}{T} \approx 3{,}07\,\text{km/s}$. Satelliitti ja antenni kiertävät Maan akselin ympäri samassa ajassa ja samaan suuntaan. Siksi satelliitti näyttää pysyvän paikallaan, kun sitä katsotaan antennista.

<svg data-fig="geo" viewBox="0 0 600 600" role="img" aria-label="Kaavakuva pohjoisnavan suunnasta. Säteet ovat mittakaavassa. Keskellä on Maa. Maan ympäri kulkee katkoviivana geostationaarinen rata. Radan säde r on noin 42 200 km eli noin 6,6 Maan sädettä. Maa pyörii ja satelliitti kiertää samaan suuntaan, vastapäivään. Kumpikin tekee kierroksen ajassa T = 23 h 56 min. Satelliitin sininen nopeusnuoli on radan tangentin suuntainen. Punainen gravitaatiovoiman nuoli osoittaa Maan keskipisteeseen. Maan pinnalla on antennin paikka. Se on päiväntasaajan ja navan välissä. Antennista kulkee katkoviiva satelliittiin. Kuuden tunnin kuluttua antenni ja satelliitti ovat kumpikin kiertyneet neljänneskierroksen. Uusi näkösuora on piirretty himmeästi. Se on sama viiva kiertyneenä." style="max-width:100%;font-size:26px">
  <image href="pics/fy9/fy9-ympyraliike-geo.webp" x="0" y="0" width="600" height="600" preserveAspectRatio="none"/>
  <foreignObject x="166.5" y="57.5" width="35" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:26px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <foreignObject x="297.5" y="155" width="35" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:26px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <foreignObject x="362" y="248.5" width="103" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:26px">$\text{antenni}$</div></foreignObject>
  <foreignObject x="78" y="262.5" width="157" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:26px;color:#6b7480">$\text{6 h myöhemmin}$</div></foreignObject>
  <foreignObject x="416" y="414.5" width="103" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:26px"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$r \approx 6{,}6\,R$</span></div></foreignObject>
  <foreignObject x="208" y="10.5" width="184" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:26px">$T = 23\,\text{h}\;56\,\text{min}$</div></foreignObject>
  <foreignObject x="161" y="564.5" width="278" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:26px;color:#6b7480">$\text{radan säde } r \approx 42\,200\,\text{km}$</div></foreignObject>
  <foreignObject x="187" y="484" width="226" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#6b7480">$\text{pohjoisnavan suunnasta}$</div></foreignObject>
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
