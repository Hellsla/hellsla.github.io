# Newtonin lait ja voimakuvio

> **Miksi** auto saa peräkärryn liikkeelle, vaikka kärry vetää autoa taaksepäin yhtä suurella voimalla kuin auto vetää kärryä eteenpäin?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Kuvitus: syksyinen iltapäivä järven rannalla. Edessä on tie. Tiellä punainen henkilöauto vetää pientä peräkärryä. Kärryssä on polttopuita. Auto ja kärry on yhdistetty vetoaisalla. Tien takana on järvi. Järven toisella rannalla on metsää. Tien vieressä kasvaa koivuja ja kuusia." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-voimat-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Ydinajatus

Kaikki tämän tunnin tehtävät ratkaistaan samalla tavalla: **ensin voimakuvio, sitten liikeyhtälö**. Toimi näin:

1. Valitse kappale.
2. Luettele sen vuorovaikutukset eli ne kappaleet, jotka vaikuttavat siihen.
3. Piirrä jokaisesta vuorovaikutuksesta yksi voima. Voimakuviossa kappale on suorakulmio. Jokainen voima lähtee vaikutuskohdastaan eli siitä kohdasta, johon voima osuu.
4. Valitse akselit.
5. Kirjoita Newtonin toinen laki kunkin akselin suuntaan.

Kokeessa voimakuviosta menee pisteitä, jos kuviosta puuttuu voima, siinä on ylimääräinen voima tai voima on piirretty väärään suuntaan.

<svg data-fig="kartta" viewBox="0 0 344 754" role="img" aria-label="Tunnistuskaavio: mistä tiedän, mitä lakia käytän? Aloita voimakuviosta ja katso, mikä tehtävän merkki sopii. Jokaisen merkin vieressä on pieni kuva tilanteesta. Vakionopeus tai levossa: kiihtyvyys on nolla, joten voimien summa on nolla. Kuvassa laatikko liikkuu tasaisella nopeudella oikealle. Paino ja tukivoima ovat yhtä pitkät. Lähtee levosta tai kiihtyy: voimien summa on massa kertaa kiihtyvyys. Kuvassa laatikkoa vedetään oikealle voimalla, joka on suurempi kuin kitka. Kiihtyvyys osoittaa oikealle. Tanko tai vipu pysyy paikallaan: myös momenttien summa on nolla. Kuvassa lankku on kolmion muotoisen tukipisteen päällä. Vasemmalla on painava kappale lähellä tukipistettä. Oikealla on kevyt kappale kaukana tukipisteestä. Painot G yksi ja G kaksi ovat nuolia. Etäisyydet r yksi ja r kaksi on merkitty. Kaksi kappaletta köydellä: kirjoita oma liikeyhtälö kummallekin kappaleelle. Kuvassa massat m yksi ja m kaksi ovat köydellä yhdessä. Köyden voimat T yksi ja T kaksi ovat köyden suuntaiset. Oikeaa kappaletta vedetään voimalla F. Kiihtyvyys osoittaa oikealle. Kitkaton pinta: ei kitkavoimaa. Kuvassa laatikko liukuu jäällä oikealle. Vain paino ja tukivoima vaikuttavat. Liukuu karhealla pinnalla: liukukitka on kitkakerroin kertaa tukivoima. Kuvassa laatikko liukuu karhealla pinnalla oikealle. Liukukitka osoittaa vasemmalle. Pysyy paikallaan vaikka vedetään: lepokitka, enintään lähtökitkan suuruinen. Kuvassa laatikkoa vedetään oikealle voimalla F. Lepokitka vasemmalle on yhtä suuri. Alkaa juuri liukua: täysin kehittynyt lepokitka eli lähtökitka on lepokitkakerroin kertaa tukivoima. Kuvassa vetävä voima ja lähtökitka ovat suurimmillaan ja yhtä suuret. Putoaa, ilmanvastus, nopeus tasaantuu: voimat ovat tasapainossa ja ilmanvastus on yhtä suuri kuin paino. Kuvassa putoavaan kappaleeseen vaikuttaa alas paino ja ylös yhtä suuri ilmanvastus. Nopeus osoittaa alas." class="fig-rows1" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="336" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="4" y="27" width="336" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{voimakuvio ensin, sitten tunnusmerkki}$</div></foreignObject>
  <path d="M4,51.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,56)">
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="13" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M18,36 L18,61" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M20.6,56.2 L18,61 L15.4,56.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="1" y="51.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}$</div></foreignObject>
  <path d="M30,36 L30,9" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M27.4,13.8 L30,9 L32.6,13.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="12" y="5.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{N}$</div></foreignObject>
  <path d="M40,36 L59,36" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M54.2,33.4 L59,36 L54.2,38.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="43" y="20.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="64" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{vakionopeus tai levossa}$</div></foreignObject>
  <foreignObject x="78" y="89" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ a = 0\;\;$</div></foreignObject>
  <rect x="162" y="87" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="166" y="90" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\overline{F} = \overline{0}$</div></foreignObject>
  <path d="M4,123.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,128)">
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="23" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M45,36 L62,36" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,33.4 L62,36 L57.2,38.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="20.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M23,40 L9,40" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M13.8,42.6 L9,40 L13.8,37.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="3" y="49.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\mu}$</div></foreignObject>
  <path d="M10,12 L34,12" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M29.2,9.4 L34,12 L29.2,14.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="36" y="5.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{a}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="136" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{lähtee levosta tai kiihtyy}$</div></foreignObject>
  <foreignObject x="78" y="161" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ a \neq 0\;\;$</div></foreignObject>
  <rect x="162" y="159" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="166" y="162" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\overline{F} = m\overline{a}$</div></foreignObject>
  <path d="M4,195.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,200)">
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
  <foreignObject x="78" y="208" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{tanko tai vipu pysyy paikallaan}$</div></foreignObject>
  <foreignObject x="78" y="233" width="143" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{myös momentit}$</div></foreignObject>
  <rect x="229" y="231" width="80" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="233" y="234" width="72" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma M = 0$</div></foreignObject>
  <path d="M4,267.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,278)">
  <path d="M3,50 H61" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="3" y="34" width="14" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="36" y="30" width="16" height="20" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="3" y="36.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$m_1$</div></foreignObject>
  <foreignObject x="37" y="34.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$m_2$</div></foreignObject>
  <path d="M17,43 H36" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M17,43 L27,43" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M22.2,40.4 L27,43 L22.2,45.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M36,43 L26,43" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M30.8,45.6 L26,43 L30.8,40.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="11" y="24.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$\overline{T}_1$</div></foreignObject>
  <foreignObject x="26" y="12.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$\overline{T}_2$</div></foreignObject>
  <path d="M52,40 L62,40" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,37.4 L62,40 L57.2,42.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="51" y="23.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M16,8 L40,8" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M35.2,5.4 L40,8 L35.2,10.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="42" y="1.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{a}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="272" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kaksi kappaletta köydellä}$</div></foreignObject>
  <foreignObject x="78" y="297" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{yhtälö kummallekin}$</div></foreignObject>
  <rect x="78" y="322" width="112" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="325" width="104" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma F_i = m_i a_i$</div></foreignObject>
  <path d="M4,351.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,356)">
  <rect x="4" y="44" width="56" height="6" rx="2" fill="#dfe6d5"/>
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M12,47 h8 M30,47 h8 M46,47 h8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="13" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M18,36 L18,61" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M20.6,56.2 L18,61 L15.4,56.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="0" y="51.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}$</div></foreignObject>
  <path d="M30,36 L30,9" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M27.4,13.8 L30,9 L32.6,13.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33" y="6.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{N}$</div></foreignObject>
  <path d="M40,36 L59,36" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M54.2,33.4 L59,36 L54.2,38.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="43" y="20.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="364" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kitkaton pinta}$</div></foreignObject>
  <foreignObject x="78" y="389" width="153" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{ei kitkavoimaa}$</div></foreignObject>
  <rect x="239" y="387" width="76" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="243" y="390" width="68" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\mu = 0$</div></foreignObject>
  <path d="M4,423.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,428)">
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M10,45 l-4,5 M20,45 l-4,5 M30,45 l-4,5 M40,45 l-4,5 M50,45 l-4,5" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="27" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M27,42 L8,42" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M12.8,44.6 L8,42 L12.8,39.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="6" y="24.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\mu}$</div></foreignObject>
  <path d="M46,8 L62,8" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,5.4 L62,8 L57.2,10.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="29" y="1.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="436" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{liukuu karhealla pinnalla}$</div></foreignObject>
  <foreignObject x="78" y="461" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{liukukitka}$</div></foreignObject>
  <rect x="210" y="459" width="96" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="214" y="462" width="88" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\mu = \mu N$</div></foreignObject>
  <path d="M4,495.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,503)">
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M10,45 l-4,5 M20,45 l-4,5 M30,45 l-4,5 M40,45 l-4,5 M50,45 l-4,5" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="21" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M43,36 L57,36" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M52.2,33.4 L57,36 L52.2,38.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="44" y="20.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M21,42 L7,42" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M11.8,44.6 L7,42 L11.8,39.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="0" y="24.5" width="24" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\mu}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="500" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{pysyy paikallaan}$</div></foreignObject>
  <foreignObject x="78" y="522" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{vaikka vedetään}$</div></foreignObject>
  <foreignObject x="78" y="547" width="115" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lepokitka}$</div></foreignObject>
  <rect x="201" y="545" width="96" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="205" y="548" width="88" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F \le F_{\mu_0}$</div></foreignObject>
  <path d="M4,573.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,578)">
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M10,45 l-4,5 M20,45 l-4,5 M30,45 l-4,5 M40,45 l-4,5 M50,45 l-4,5" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="21" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M43,36 L60,36" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M55.2,33.4 L60,36 L55.2,38.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="44" y="20.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M21,42 L4,42" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M8.8,44.6 L4,42 L8.8,39.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="0" y="24.5" width="24" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\mu_0}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="586" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{alkaa juuri liukua}$</div></foreignObject>
  <foreignObject x="78" y="611" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lähtökitka}$</div></foreignObject>
  <rect x="210" y="609" width="116" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="214" y="612" width="108" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_{\mu_0} = \mu_0 N$</div></foreignObject>
  <path d="M4,645.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,667)">
  <rect x="17" y="24" width="20" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M22,40 L22,62" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M24.6,57.2 L22,62 L19.4,57.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="5" y="49.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}$</div></foreignObject>
  <path d="M32,24 L32,3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M29.4,7.8 L32,3 L34.6,7.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="34" y="3.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\text{v}}$</div></foreignObject>
  <path d="M55,14 L55,46" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.6,41.2 L55,46 L52.4,41.2" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="49.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="650" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{putoaa, ilmanvastus,}$</div></foreignObject>
  <foreignObject x="78" y="672" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{nopeus tasaantuu}$</div></foreignObject>
  <foreignObject x="78" y="697" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{voimat tasapainossa}$</div></foreignObject>
  <rect x="78" y="722" width="88" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="725" width="80" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\text{v} = G$</div></foreignObject>
  <path d="M4,751.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-2" viewBox="0 0 702 444" role="img" aria-label="Tunnistuskaavio: mistä tiedän, mitä lakia käytän? Aloita voimakuviosta ja katso, mikä tehtävän merkki sopii. Jokaisen merkin vieressä on pieni kuva tilanteesta. Vakionopeus tai levossa: kiihtyvyys on nolla, joten voimien summa on nolla. Kuvassa laatikko liikkuu tasaisella nopeudella oikealle. Paino ja tukivoima ovat yhtä pitkät. Lähtee levosta tai kiihtyy: voimien summa on massa kertaa kiihtyvyys. Kuvassa laatikkoa vedetään oikealle voimalla, joka on suurempi kuin kitka. Kiihtyvyys osoittaa oikealle. Tanko tai vipu pysyy paikallaan: myös momenttien summa on nolla. Kuvassa lankku on kolmion muotoisen tukipisteen päällä. Vasemmalla on painava kappale lähellä tukipistettä. Oikealla on kevyt kappale kaukana tukipisteestä. Painot G yksi ja G kaksi ovat nuolia. Etäisyydet r yksi ja r kaksi on merkitty. Kaksi kappaletta köydellä: kirjoita oma liikeyhtälö kummallekin kappaleelle. Kuvassa massat m yksi ja m kaksi ovat köydellä yhdessä. Köyden voimat T yksi ja T kaksi ovat köyden suuntaiset. Oikeaa kappaletta vedetään voimalla F. Kiihtyvyys osoittaa oikealle. Kitkaton pinta: ei kitkavoimaa. Kuvassa laatikko liukuu jäällä oikealle. Vain paino ja tukivoima vaikuttavat. Liukuu karhealla pinnalla: liukukitka on kitkakerroin kertaa tukivoima. Kuvassa laatikko liukuu karhealla pinnalla oikealle. Liukukitka osoittaa vasemmalle. Pysyy paikallaan vaikka vedetään: lepokitka, enintään lähtökitkan suuruinen. Kuvassa laatikkoa vedetään oikealle voimalla F. Lepokitka vasemmalle on yhtä suuri. Alkaa juuri liukua: täysin kehittynyt lepokitka eli lähtökitka on lepokitkakerroin kertaa tukivoima. Kuvassa vetävä voima ja lähtökitka ovat suurimmillaan ja yhtä suuret. Putoaa, ilmanvastus, nopeus tasaantuu: voimat ovat tasapainossa ja ilmanvastus on yhtä suuri kuin paino. Kuvassa putoavaan kappaleeseen vaikuttaa alas paino ja ylös yhtä suuri ilmanvastus. Nopeus osoittaa alas." class="fig-rows2" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="223" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="233" y="4" width="465" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{voimakuvio ensin, sitten tunnusmerkki}$</div></foreignObject>
  <path d="M4,29.5 h694" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,34)">
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="13" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M18,36 L18,61" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M20.6,56.2 L18,61 L15.4,56.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="1" y="51.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}$</div></foreignObject>
  <path d="M30,36 L30,9" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M27.4,13.8 L30,9 L32.6,13.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="12" y="5.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{N}$</div></foreignObject>
  <path d="M40,36 L59,36" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M54.2,33.4 L59,36 L54.2,38.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="43" y="20.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="42" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{vakionopeus tai levossa}$</div></foreignObject>
  <foreignObject x="78" y="67" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ a = 0\;\;$</div></foreignObject>
  <rect x="162" y="65" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="166" y="68" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\overline{F} = \overline{0}$</div></foreignObject>
  <path d="M4,101.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,34)">
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="23" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M45,36 L62,36" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,33.4 L62,36 L57.2,38.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="20.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M23,40 L9,40" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M13.8,42.6 L9,40 L13.8,37.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="3" y="49.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\mu}$</div></foreignObject>
  <path d="M10,12 L34,12" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M29.2,9.4 L34,12 L29.2,14.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="36" y="5.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{a}$</div></foreignObject>
  </g>
  <foreignObject x="436" y="42" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{lähtee levosta tai kiihtyy}$</div></foreignObject>
  <foreignObject x="436" y="67" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ a \neq 0\;\;$</div></foreignObject>
  <rect x="520" y="65" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="524" y="68" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\overline{F} = m\overline{a}$</div></foreignObject>
  <path d="M362,101.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,112)">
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
  <foreignObject x="78" y="120" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{tanko tai vipu pysyy paikallaan}$</div></foreignObject>
  <foreignObject x="78" y="145" width="143" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{myös momentit}$</div></foreignObject>
  <rect x="229" y="143" width="80" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="233" y="146" width="72" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma M = 0$</div></foreignObject>
  <path d="M4,185.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,112)">
  <path d="M3,50 H61" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="3" y="34" width="14" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="36" y="30" width="16" height="20" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="3" y="36.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$m_1$</div></foreignObject>
  <foreignObject x="37" y="34.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$m_2$</div></foreignObject>
  <path d="M17,43 H36" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M17,43 L27,43" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M22.2,40.4 L27,43 L22.2,45.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M36,43 L26,43" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M30.8,45.6 L26,43 L30.8,40.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="11" y="24.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$\overline{T}_1$</div></foreignObject>
  <foreignObject x="26" y="12.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$\overline{T}_2$</div></foreignObject>
  <path d="M52,40 L62,40" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,37.4 L62,40 L57.2,42.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="51" y="23.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M16,8 L40,8" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M35.2,5.4 L40,8 L35.2,10.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="42" y="1.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{a}$</div></foreignObject>
  </g>
  <foreignObject x="436" y="106" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kaksi kappaletta köydellä}$</div></foreignObject>
  <foreignObject x="436" y="131" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{yhtälö kummallekin}$</div></foreignObject>
  <rect x="436" y="156" width="112" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="159" width="104" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma F_i = m_i a_i$</div></foreignObject>
  <path d="M362,185.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,190)">
  <rect x="4" y="44" width="56" height="6" rx="2" fill="#dfe6d5"/>
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M12,47 h8 M30,47 h8 M46,47 h8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="13" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M18,36 L18,61" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M20.6,56.2 L18,61 L15.4,56.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="0" y="51.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}$</div></foreignObject>
  <path d="M30,36 L30,9" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M27.4,13.8 L30,9 L32.6,13.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33" y="6.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{N}$</div></foreignObject>
  <path d="M40,36 L59,36" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M54.2,33.4 L59,36 L54.2,38.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="43" y="20.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="198" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kitkaton pinta}$</div></foreignObject>
  <foreignObject x="78" y="223" width="153" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{ei kitkavoimaa}$</div></foreignObject>
  <rect x="239" y="221" width="76" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="243" y="224" width="68" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\mu = 0$</div></foreignObject>
  <path d="M4,257.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,190)">
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M10,45 l-4,5 M20,45 l-4,5 M30,45 l-4,5 M40,45 l-4,5 M50,45 l-4,5" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="27" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M27,42 L8,42" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M12.8,44.6 L8,42 L12.8,39.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="6" y="24.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\mu}$</div></foreignObject>
  <path d="M46,8 L62,8" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,5.4 L62,8 L57.2,10.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="29" y="1.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="436" y="198" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{liukuu karhealla pinnalla}$</div></foreignObject>
  <foreignObject x="436" y="223" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{liukukitka}$</div></foreignObject>
  <rect x="568" y="221" width="96" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="572" y="224" width="88" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\mu = \mu N$</div></foreignObject>
  <path d="M362,257.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,265)">
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M10,45 l-4,5 M20,45 l-4,5 M30,45 l-4,5 M40,45 l-4,5 M50,45 l-4,5" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="21" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M43,36 L57,36" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M52.2,33.4 L57,36 L52.2,38.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="44" y="20.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M21,42 L7,42" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M11.8,44.6 L7,42 L11.8,39.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="0" y="24.5" width="24" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\mu}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="262" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{pysyy paikallaan}$</div></foreignObject>
  <foreignObject x="78" y="284" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{vaikka vedetään}$</div></foreignObject>
  <foreignObject x="78" y="309" width="115" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lepokitka}$</div></foreignObject>
  <rect x="201" y="307" width="96" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="205" y="310" width="88" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F \le F_{\mu_0}$</div></foreignObject>
  <path d="M4,335.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,265)">
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M10,45 l-4,5 M20,45 l-4,5 M30,45 l-4,5 M40,45 l-4,5 M50,45 l-4,5" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="21" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M43,36 L60,36" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M55.2,33.4 L60,36 L55.2,38.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="44" y="20.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M21,42 L4,42" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M8.8,44.6 L4,42 L8.8,39.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="0" y="24.5" width="24" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\mu_0}$</div></foreignObject>
  </g>
  <foreignObject x="436" y="273" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{alkaa juuri liukua}$</div></foreignObject>
  <foreignObject x="436" y="298" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lähtökitka}$</div></foreignObject>
  <rect x="568" y="296" width="116" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="572" y="299" width="108" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_{\mu_0} = \mu_0 N$</div></foreignObject>
  <path d="M362,335.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,357)">
  <rect x="17" y="24" width="20" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M22,40 L22,62" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M24.6,57.2 L22,62 L19.4,57.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="5" y="49.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}$</div></foreignObject>
  <path d="M32,24 L32,3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M29.4,7.8 L32,3 L34.6,7.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="34" y="3.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\text{v}}$</div></foreignObject>
  <path d="M55,14 L55,46" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.6,41.2 L55,46 L52.4,41.2" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="49.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="340" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{putoaa, ilmanvastus,}$</div></foreignObject>
  <foreignObject x="78" y="362" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{nopeus tasaantuu}$</div></foreignObject>
  <foreignObject x="78" y="387" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{voimat tasapainossa}$</div></foreignObject>
  <rect x="78" y="412" width="88" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="415" width="80" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\text{v} = G$</div></foreignObject>
  <path d="M4,441.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-3" viewBox="0 0 1060 294" role="img" aria-label="Tunnistuskaavio: mistä tiedän, mitä lakia käytän? Aloita voimakuviosta ja katso, mikä tehtävän merkki sopii. Jokaisen merkin vieressä on pieni kuva tilanteesta. Vakionopeus tai levossa: kiihtyvyys on nolla, joten voimien summa on nolla. Kuvassa laatikko liikkuu tasaisella nopeudella oikealle. Paino ja tukivoima ovat yhtä pitkät. Lähtee levosta tai kiihtyy: voimien summa on massa kertaa kiihtyvyys. Kuvassa laatikkoa vedetään oikealle voimalla, joka on suurempi kuin kitka. Kiihtyvyys osoittaa oikealle. Tanko tai vipu pysyy paikallaan: myös momenttien summa on nolla. Kuvassa lankku on kolmion muotoisen tukipisteen päällä. Vasemmalla on painava kappale lähellä tukipistettä. Oikealla on kevyt kappale kaukana tukipisteestä. Painot G yksi ja G kaksi ovat nuolia. Etäisyydet r yksi ja r kaksi on merkitty. Kaksi kappaletta köydellä: kirjoita oma liikeyhtälö kummallekin kappaleelle. Kuvassa massat m yksi ja m kaksi ovat köydellä yhdessä. Köyden voimat T yksi ja T kaksi ovat köyden suuntaiset. Oikeaa kappaletta vedetään voimalla F. Kiihtyvyys osoittaa oikealle. Kitkaton pinta: ei kitkavoimaa. Kuvassa laatikko liukuu jäällä oikealle. Vain paino ja tukivoima vaikuttavat. Liukuu karhealla pinnalla: liukukitka on kitkakerroin kertaa tukivoima. Kuvassa laatikko liukuu karhealla pinnalla oikealle. Liukukitka osoittaa vasemmalle. Pysyy paikallaan vaikka vedetään: lepokitka, enintään lähtökitkan suuruinen. Kuvassa laatikkoa vedetään oikealle voimalla F. Lepokitka vasemmalle on yhtä suuri. Alkaa juuri liukua: täysin kehittynyt lepokitka eli lähtökitka on lepokitkakerroin kertaa tukivoima. Kuvassa vetävä voima ja lähtökitka ovat suurimmillaan ja yhtä suuret. Putoaa, ilmanvastus, nopeus tasaantuu: voimat ovat tasapainossa ja ilmanvastus on yhtä suuri kuin paino. Kuvassa putoavaan kappaleeseen vaikuttaa alas paino ja ylös yhtä suuri ilmanvastus. Nopeus osoittaa alas." class="fig-rows3" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="223" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="233" y="4" width="823" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{voimakuvio ensin, sitten tunnusmerkki}$</div></foreignObject>
  <path d="M4,29.5 h1052" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,34)">
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="13" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M18,36 L18,61" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M20.6,56.2 L18,61 L15.4,56.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="1" y="51.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}$</div></foreignObject>
  <path d="M30,36 L30,9" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M27.4,13.8 L30,9 L32.6,13.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="12" y="5.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{N}$</div></foreignObject>
  <path d="M40,36 L59,36" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M54.2,33.4 L59,36 L54.2,38.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="43" y="20.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="42" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{vakionopeus tai levossa}$</div></foreignObject>
  <foreignObject x="78" y="67" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ a = 0\;\;$</div></foreignObject>
  <rect x="162" y="65" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="166" y="68" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\overline{F} = \overline{0}$</div></foreignObject>
  <path d="M4,101.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,34)">
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="23" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M45,36 L62,36" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,33.4 L62,36 L57.2,38.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="20.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M23,40 L9,40" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M13.8,42.6 L9,40 L13.8,37.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="3" y="49.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\mu}$</div></foreignObject>
  <path d="M10,12 L34,12" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M29.2,9.4 L34,12 L29.2,14.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="36" y="5.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{a}$</div></foreignObject>
  </g>
  <foreignObject x="436" y="42" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{lähtee levosta tai kiihtyy}$</div></foreignObject>
  <foreignObject x="436" y="67" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ a \neq 0\;\;$</div></foreignObject>
  <rect x="520" y="65" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="524" y="68" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\overline{F} = m\overline{a}$</div></foreignObject>
  <path d="M362,101.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,34)">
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
  <foreignObject x="794" y="42" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{tanko tai vipu pysyy paikallaan}$</div></foreignObject>
  <foreignObject x="794" y="67" width="143" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{myös momentit}$</div></foreignObject>
  <rect x="945" y="65" width="80" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="949" y="68" width="72" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma M = 0$</div></foreignObject>
  <path d="M720,101.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,112)">
  <path d="M3,50 H61" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="3" y="34" width="14" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="36" y="30" width="16" height="20" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="3" y="36.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$m_1$</div></foreignObject>
  <foreignObject x="37" y="34.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$m_2$</div></foreignObject>
  <path d="M17,43 H36" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M17,43 L27,43" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M22.2,40.4 L27,43 L22.2,45.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M36,43 L26,43" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M30.8,45.6 L26,43 L30.8,40.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="11" y="24.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$\overline{T}_1$</div></foreignObject>
  <foreignObject x="26" y="12.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$\overline{T}_2$</div></foreignObject>
  <path d="M52,40 L62,40" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,37.4 L62,40 L57.2,42.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="51" y="23.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M16,8 L40,8" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M35.2,5.4 L40,8 L35.2,10.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="42" y="1.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{a}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="106" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kaksi kappaletta köydellä}$</div></foreignObject>
  <foreignObject x="78" y="131" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{yhtälö kummallekin}$</div></foreignObject>
  <rect x="78" y="156" width="112" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="159" width="104" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma F_i = m_i a_i$</div></foreignObject>
  <path d="M4,185.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,112)">
  <rect x="4" y="44" width="56" height="6" rx="2" fill="#dfe6d5"/>
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M12,47 h8 M30,47 h8 M46,47 h8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="13" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M18,36 L18,61" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M20.6,56.2 L18,61 L15.4,56.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="0" y="51.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}$</div></foreignObject>
  <path d="M30,36 L30,9" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M27.4,13.8 L30,9 L32.6,13.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33" y="6.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{N}$</div></foreignObject>
  <path d="M40,36 L59,36" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M54.2,33.4 L59,36 L54.2,38.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="43" y="20.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="436" y="120" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kitkaton pinta}$</div></foreignObject>
  <foreignObject x="436" y="145" width="153" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{ei kitkavoimaa}$</div></foreignObject>
  <rect x="597" y="143" width="76" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="601" y="146" width="68" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\mu = 0$</div></foreignObject>
  <path d="M362,185.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,112)">
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M10,45 l-4,5 M20,45 l-4,5 M30,45 l-4,5 M40,45 l-4,5 M50,45 l-4,5" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="27" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M27,42 L8,42" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M12.8,44.6 L8,42 L12.8,39.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="6" y="24.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\mu}$</div></foreignObject>
  <path d="M46,8 L62,8" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,5.4 L62,8 L57.2,10.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="29" y="1.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="794" y="120" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{liukuu karhealla pinnalla}$</div></foreignObject>
  <foreignObject x="794" y="145" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{liukukitka}$</div></foreignObject>
  <rect x="926" y="143" width="96" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="930" y="146" width="88" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\mu = \mu N$</div></foreignObject>
  <path d="M720,185.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,207)">
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M10,45 l-4,5 M20,45 l-4,5 M30,45 l-4,5 M40,45 l-4,5 M50,45 l-4,5" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="21" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M43,36 L57,36" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M52.2,33.4 L57,36 L52.2,38.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="44" y="20.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M21,42 L7,42" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M11.8,44.6 L7,42 L11.8,39.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="0" y="24.5" width="24" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\mu}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="204" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{pysyy paikallaan}$</div></foreignObject>
  <foreignObject x="78" y="226" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{vaikka vedetään}$</div></foreignObject>
  <foreignObject x="78" y="251" width="115" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lepokitka}$</div></foreignObject>
  <rect x="201" y="249" width="96" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="205" y="252" width="88" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F \le F_{\mu_0}$</div></foreignObject>
  <path d="M4,291.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,207)">
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M10,45 l-4,5 M20,45 l-4,5 M30,45 l-4,5 M40,45 l-4,5 M50,45 l-4,5" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="21" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M43,36 L60,36" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M55.2,33.4 L60,36 L55.2,38.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="44" y="20.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M21,42 L4,42" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M8.8,44.6 L4,42 L8.8,39.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="0" y="24.5" width="24" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\mu_0}$</div></foreignObject>
  </g>
  <foreignObject x="436" y="215" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{alkaa juuri liukua}$</div></foreignObject>
  <foreignObject x="436" y="240" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lähtökitka}$</div></foreignObject>
  <rect x="568" y="238" width="116" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="572" y="241" width="108" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_{\mu_0} = \mu_0 N$</div></foreignObject>
  <path d="M362,291.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,207)">
  <rect x="17" y="24" width="20" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M22,40 L22,62" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M24.6,57.2 L22,62 L19.4,57.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="5" y="49.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}$</div></foreignObject>
  <path d="M32,24 L32,3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M29.4,7.8 L32,3 L34.6,7.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="34" y="3.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\text{v}}$</div></foreignObject>
  <path d="M55,14 L55,46" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.6,41.2 L55,46 L52.4,41.2" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="49.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="794" y="190" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{putoaa, ilmanvastus,}$</div></foreignObject>
  <foreignObject x="794" y="212" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{nopeus tasaantuu}$</div></foreignObject>
  <foreignObject x="794" y="237" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{voimat tasapainossa}$</div></foreignObject>
  <rect x="794" y="262" width="88" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="265" width="80" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\text{v} = G$</div></foreignObject>
  <path d="M720,291.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>

Alun kysymys ratkeaa, kun valitaan kappale. Auto ja kärry vaikuttavat toisiinsa yhtä suurilla voimilla. Voimat vaikuttavat kuitenkin **eri kappaleisiin**. Siksi ne eivät kumoa toisiaan eli eivät poista toistensa vaikutusta. Kärryn liikkeen ratkaisevat vain ne voimat, jotka vaikuttavat kärryyn. Kun auto kiihdyttää, vetoaisa vetää kärryä eteenpäin enemmän kuin vierimisvastus jarruttaa sitä.

```pysahdy
Auto vetää kärryä eteenpäin ja kärry vetää autoa taaksepäin yhtä suurella voimalla. Miksi nämä voimat eivät kumoa toisiaan?
---
Ne vaikuttavat eri kappaleisiin. Kärryn liikkeen ratkaisevat vain ne voimat, jotka vaikuttavat kärryyn.
```

## Kaava: Newtonin lait ja voimat

### Newtonin lait

```kaavat
\Sigma\overline{F} = \overline{0} \ \Leftrightarrow\ \overline{v} = \text{vakio}
Newtonin 2. laki (dynamiikan peruslaki) :: \Sigma\overline{F} = m\overline{a}
\overline{F}_{AB} = -\overline{F}_{BA}
```

Kaavoissa $\Sigma\overline{F}$ on kappaleeseen vaikuttavien voimien summa ($\text{N}$), $m$ on massa ($\text{kg}$) ja $\overline{a}$ on kiihtyvyys ($\text{m/s}^2$). $\overline{F}_{AB}$ on voima, jolla A vaikuttaa B:hen. Laskussa toinen laki kirjoitetaan komponenteittain eli erikseen kummankin akselin suuntaan: $\Sigma F_x = ma_x$ ja $\Sigma F_y = ma_y$. Vinon voiman komponentit ovat $F\cos\alpha$ ja $F\sin\alpha$. Kokonaisvoima osoittaa aina kiihtyvyyden suuntaan. Se ei aina osoita nopeuden suuntaan.

```pysahdy
Kappale jarruttaa suoralla tiellä. Mihin suuntaan kappaleeseen vaikuttavien voimien summa osoittaa?
---
Kiihtyvyyden suuntaan. Nyt se on liikettä vastaan. Kokonaisvoima ei aina osoita nopeuden suuntaan.
```

### Paino, kitka ja rinne

```kaavat
kappaleeseen vaikuttava painovoima Maan pinnalla :: \overline{G} = m\overline{g}
liukukitka :: F_\mu = \mu N
lähtökitka, eli täysin kehittynyt lepokitka :: F_{\mu_0} = \mu_0 N
```

Kaavoissa $\overline{g}$ on putoamiskiihtyvyys ja $g = 9{,}81\,\text{m/s}^2$. Painon suuruus on siis $G = mg$. $N$ on tukivoima ($\text{N}$), $\mu$ on liukukitkakerroin ja $\mu_0$ on lepokitkakerroin. Lepokitka on vain niin suuri kuin tilanne vaatii. Se on enintään yhtä suuri kuin lähtökitka $F_{\mu_0}$. Se vastustaa sitä, että pinnat liukuvat toistensa suhteen. Se ei aina vastusta liikettä. Kaavat ovat kokeellisia malleja kuiville pinnoille. Voimakuvioissa $\overline{F}_\mu$ tarkoittaa kumpaa tahansa kitkaa, lepokitkaa tai liukukitkaa.

Rinteen kaltevuuskulma on $\alpha$. Rinteessä painon komponentit ovat $G_x = mg\sin\alpha$ rinnettä alas ja $G_y = mg\cos\alpha$ rinnettä kohti. Joskus pintaa vastaan kohtisuorassa vaikuttavat vain paino ja tukivoima. Silloin $N = mg\cos\alpha$. Komponentit eivät ole uusia voimia. Ne piirretään katkoviivoilla, ja ne korvaavat painon laskussa.

<svg data-fig="kalteva" viewBox="0 0 600 380" role="img" aria-label="Kaksi kuvaa. Vasemmalla on tilannekuva: muovipulkka liukuu lumista rinnettä alas vasemmalle. Rinne nousee oikealle. Rinteen ja vaakatason välinen kulma on alfa. Pulkan yllä on sininen nopeusnuoli ja oranssi kiihtyvyysnuoli. Ne osoittavat rinnettä alas. Oikealla on pulkan voimakuvio. Pulkka on suorakulmio, joka on kallistettu rinteen suuntaiseksi. Paino G lähtee keskipisteestä suoraan alas. Tukivoima N lähtee alapinnasta. Se on kohtisuorassa rinnettä vastaan ja osoittaa rinteestä ulospäin. Liukukitka F myy lähtee alapinnan ylemmästä kulmasta ja osoittaa rinnettä ylös. Painon komponentit on piirretty katkoviivoilla keskipisteestä: G x osoittaa rinnettä alas, ja G y osoittaa kohtisuoraan rinnettä kohti. Komponentti G y on yhtä pitkä kuin tukivoima. G x on selvästi pidempi kuin kitka. Siksi voimien summa osoittaa rinnettä alas. Nuolten pituudet ovat mittakaavassa." style="max-width:100%;font-size:28px">
  <image href="pics/fy9/fy9-voimat-kalteva.webp" x="0" y="0" width="600" height="387.5" preserveAspectRatio="none"/>
  <foreignObject x="46" y="5" width="168" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px;color:#6b7480">$\text{tilannekuva}$</div></foreignObject>
  <foreignObject x="153.5" y="174.5" width="37" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:28px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <foreignObject x="135" y="134.5" width="37" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:28px;color:#e8590c">$\overline{a}$</div></foreignObject>
  <foreignObject x="92.5" y="285" width="23" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px">$\alpha$</div></foreignObject>
  <foreignObject x="373" y="5" width="154" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px;color:#6b7480">$\text{voimakuvio}$</div></foreignObject>
  <foreignObject x="409.5" y="326" width="37" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <foreignObject x="388.5" y="45.5" width="37" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px;color:#c92a2a">$\overline{N}$</div></foreignObject>
  <foreignObject x="509.5" y="142" width="52" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px;color:#c92a2a">$\overline{F}_{\mu}$</div></foreignObject>
  <foreignObject x="338.5" y="189" width="52" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px;color:#c92a2a">$\overline{G}_{x}$</div></foreignObject>
  <foreignObject x="501.5" y="284" width="52" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px;color:#c92a2a">$\overline{G}_{y}$</div></foreignObject>
  <foreignObject x="450.5" y="223" width="23" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px">$\alpha$</div></foreignObject>
</svg>

```pysahdy
Kappale liukuu rinnettä, jonka kaltevuuskulma on $\alpha$. Pintaa vastaan kohtisuorassa vaikuttavat vain paino ja tukivoima. Kuinka suuri tukivoima on?
---
$N = mg\cos\alpha$. Tukivoima kumoaa painon komponentin $G_y$, joka on kohtisuoraan pintaa vasten. Se on pienempi kuin $mg$.
```

### Kytketyt kappaleet ja ilmanvastus

Kytketyt kappaleet ovat kappaleita, jotka on yhdistetty esimerkiksi langalla. Jokaiselle kytketylle kappaleelle piirretään oma voimakuvio ja kirjoitetaan oma liikeyhtälö. Lanka voi olla kevyt ja venymätön, ja väkipyörä voi olla kevyt ja kitkaton. Silloin kappaleiden kiihtyvyydet ovat yhtä suuret, ja langan jännitysvoimat ovat yhtä suuret. Ilmanvastus $\overline{F}_\text{v}$ osoittaa nopeutta vastaan. Se kasvaa, kun nopeus kasvaa. Rajanopeudella kiihtyvyys on nolla, joten $F_\text{v} = G$.

## Yleisiä virheitä {Virheet}

- **Liikkeen suuntainen voima.** Liukuvaan kappaleeseen ei vaikuta mikään voima eteenpäin. Jokaisella voimalla on aiheuttaja, joka on toinen kappale.
- **Voima ja vastavoima samassa kuviossa.** Ne vaikuttavat eri kappaleisiin. Siksi ne eivät kumoa toisiaan.
- **$N = mg$ aina.** Rinteessä, vinossa vedossa ja kiihtyvässä hississä tukivoima ei ole yhtä suuri kuin paino.
- **$F_\mu = \mu_0 N$ levossa.** Kun kappale on levossa, kitka on vain niin suuri kuin tilanne vaatii. $\mu_0 N$ on sen yläraja eli suurin mahdollinen arvo.
- **Kytketyt: $T = m_2 g$.** Kun riippuva kappale kiihtyy alas, langan jännitysvoima on pienempi kuin kappaleen paino.
- **Komponentit voimien lisäksi.** Jos laskussa on sekä paino että sen komponentit, paino lasketaan kaksi kertaa.

## Kertaa tarvittaessa {Kertaa}

- Ensimmäinen ja kolmas laki: [*Vuorovaikutus ja voima: Newtonin ensimmäinen ja kolmas laki*](fy4-3.html). Toinen laki: [*Newtonin toinen laki*](fy4-4.html).
- Voimakuvion kahdeksan vaihetta ja komponentit: [*Voimakuvio ja voimien yhteisvaikutus*](fy4-5.html).
- Paino, lepo- ja liukukitka ja rinne: [*Paino, kitka ja kalteva taso*](fy4-6.html).
- Lanka ja väkipyörä: [*Liikeyhtälö kytketyille kappaleille*](fy4-13.html). Rajanopeus: [*Ilmanvastus ja putoaminen ilmassa*](fy4-14.html).
