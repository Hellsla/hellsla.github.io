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

<svg data-fig="kartta" viewBox="0 0 380 2134" role="img" aria-label="Tunnistuskaavio: mistä tiedän, mitä lakia käytän? Aloita voimakuviosta ja katso, mikä tehtävän merkki sopii. Jokaisen merkin vieressä on pieni kuva tilanteesta. Vakionopeus tai levossa: kiihtyvyys on nolla, joten voimien summa on nolla. Kuvassa laatikko liikkuu tasaisella nopeudella oikealle. Paino ja tukivoima ovat yhtä pitkät. Lähtee levosta tai kiihtyy: voimien summa on massa kertaa kiihtyvyys. Kuvassa laatikkoa vedetään oikealle voimalla, joka on suurempi kuin kitka. Kiihtyvyys osoittaa oikealle. Tanko tai vipu pysyy paikallaan: myös momenttien summa on nolla. Kuvassa lankku on kolmion muotoisen tukipisteen päällä. Vasemmalla on painava kappale lähellä tukipistettä. Oikealla on kevyt kappale kaukana tukipisteestä. Painot G yksi ja G kaksi ovat nuolia. Etäisyydet r yksi ja r kaksi on merkitty. Kaksi kappaletta köydellä: kirjoita oma liikeyhtälö kummallekin kappaleelle. Kuvassa massat m yksi ja m kaksi ovat köydellä yhdessä. Köyden voimat T yksi ja T kaksi ovat köyden suuntaiset. Oikeaa kappaletta vedetään voimalla F. Kiihtyvyys osoittaa oikealle. Kitkaton pinta: ei kitkavoimaa. Kuvassa laatikko liukuu jäällä oikealle. Vain paino ja tukivoima vaikuttavat. Liukuu karhealla pinnalla: liukukitka on kitkakerroin kertaa tukivoima. Kuvassa laatikko liukuu karhealla pinnalla oikealle. Liukukitka osoittaa vasemmalle. Pysyy paikallaan vaikka vedetään: lepokitka, enintään lähtökitkan suuruinen. Kuvassa laatikkoa vedetään oikealle voimalla F. Lepokitka vasemmalle on yhtä suuri. Alkaa juuri liukua: täysin kehittynyt lepokitka eli lähtökitka on lepokitkakerroin kertaa tukivoima. Kuvassa vetävä voima ja lähtökitka ovat suurimmillaan ja yhtä suuret. Putoaa, ilmanvastus, nopeus tasaantuu: voimat ovat tasapainossa ja ilmanvastus on yhtä suuri kuin paino. Kuvassa putoavaan kappaleeseen vaikuttaa alas paino ja ylös yhtä suuri ilmanvastus. Nopeus osoittaa alas." style="max-width:100%;font-size:21px">
  <line x1="14" y1="80" x2="14" y2="2022" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="8" y="8" width="364" height="72" rx="12" fill="#f1dfb5" stroke="#d9b26a" stroke-width="2.5"/>
  <foreignObject x="25" y="21.5" width="330" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:21px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="20" y="52" width="340" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$\text{voimakuvio ensin, sitten tunnusmerkki}$</div></foreignObject>
  <line x1="14" y1="202" x2="30" y2="202" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="98" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="108.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{vakionopeus tai levossa}$</div></foreignObject>
  <line x1="40" y1="138" x2="362" y2="138" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="144" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ a = 0$</div></foreignObject>
  <rect x="238" y="142" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="145" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\overline{F} = \overline{0}$</div></foreignObject>
  <rect x="40" y="172" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,176) scale(1.6)">
  <line x1="8" y1="46" x2="136" y2="46" stroke="#1f2933" stroke-width="2.5" stroke-linecap="round"/>
  <rect x="34" y="26" width="28" height="20" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <line x1="48" y1="36" x2="48" y2="55" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M48,62 L44.5,54 L51.5,54 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="54" y="54.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="58" y1="46" x2="58" y2="27" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M58,20 L61.5,28 L54.5,28 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="64" y="7.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{N}$</div></foreignObject>
  <line x1="70" y1="36" x2="105" y2="36" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="106" y1="36" x2="98" y2="40.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="106" y1="36" x2="98" y2="31.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="112" y="29.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  </g>
  <line x1="14" y1="424" x2="30" y2="424" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="320" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="330.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{lähtee levosta tai kiihtyy}$</div></foreignObject>
  <line x1="40" y1="360" x2="362" y2="360" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="366" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ a \neq 0$</div></foreignObject>
  <rect x="238" y="364" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="367" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\overline{F} = m\overline{a}$</div></foreignObject>
  <rect x="40" y="394" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,398) scale(1.6)">
  <line x1="8" y1="46" x2="136" y2="46" stroke="#1f2933" stroke-width="2.5" stroke-linecap="round"/>
  <rect x="48" y="26" width="28" height="20" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <line x1="62" y1="36" x2="62" y2="55" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M62,62 L58.5,54 L65.5,54 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="68" y="54.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="72" y1="46" x2="72" y2="27" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M72,20 L75.5,28 L68.5,28 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="78" y="7.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{N}$</div></foreignObject>
  <line x1="77" y1="36" x2="112" y2="36" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M119,36 L111,39.5 L111,32.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="124" y="29.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <line x1="47" y1="46" x2="32" y2="46" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M25,46 L33,42.5 L33,49.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="23.5" y="51.5" width="25" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{F}_{\mu}$</div></foreignObject>
  <line x1="8" y1="8" x2="39" y2="8" stroke="#e8590c" stroke-width="2" stroke-linecap="butt"/>
  <line x1="40" y1="8" x2="32" y2="12.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="40" y1="8" x2="32" y2="3.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="46" y="1.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#e8590c">$\overline{a}$</div></foreignObject>
  </g>
  <line x1="14" y1="646" x2="30" y2="646" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="542" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="552.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{tanko tai vipu pysyy paikallaan}$</div></foreignObject>
  <line x1="40" y1="582" x2="362" y2="582" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="588" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{myös momentit}$</div></foreignObject>
  <rect x="238" y="586" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="589" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma M = 0$</div></foreignObject>
  <rect x="40" y="616" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,620) scale(1.6)">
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
  <line x1="14" y1="868" x2="30" y2="868" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="764" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="774.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{kaksi kappaletta köydellä}$</div></foreignObject>
  <line x1="40" y1="804" x2="362" y2="804" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="810" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{yhtälö kummallekin}$</div></foreignObject>
  <rect x="238" y="808" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="811" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma F_i = m_i a_i$</div></foreignObject>
  <rect x="40" y="838" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,842) scale(1.6)">
  <line x1="8" y1="48" x2="136" y2="48" stroke="#1f2933" stroke-width="2.5" stroke-linecap="round"/>
  <rect x="14" y="30" width="24" height="18" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <rect x="80" y="26" width="32" height="22" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <foreignObject x="15" y="32.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$m_1$</div></foreignObject>
  <foreignObject x="85" y="30.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$m_2$</div></foreignObject>
  <line x1="38" y1="38" x2="80" y2="38" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="38" y1="38" x2="51" y2="38" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M58,38 L50,41.5 L50,34.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <line x1="80" y1="38" x2="67" y2="38" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M60,38 L68,34.5 L68,41.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="33.5" y="12.5" width="25" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{T}_1$</div></foreignObject>
  <foreignObject x="59.5" y="12.5" width="25" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{T}_2$</div></foreignObject>
  <line x1="112" y1="38" x2="129" y2="38" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M136,38 L128,41.5 L128,34.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="114.5" y="17.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <line x1="30" y1="4" x2="65" y2="4" stroke="#e8590c" stroke-width="2" stroke-linecap="butt"/>
  <line x1="66" y1="4" x2="58" y2="8.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="66" y1="4" x2="58" y2="-0.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="72" y="-2.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#e8590c">$\overline{a}$</div></foreignObject>
  </g>
  <line x1="14" y1="1090" x2="30" y2="1090" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="986" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="996.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{kitkaton pinta}$</div></foreignObject>
  <line x1="40" y1="1026" x2="362" y2="1026" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1032" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{ei kitkavoimaa}$</div></foreignObject>
  <rect x="238" y="1030" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="1033" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\mu = 0$</div></foreignObject>
  <rect x="40" y="1060" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1064) scale(1.6)">
  <rect x="8" y="46" width="128" height="8" rx="3" fill="#dbeaf5"/>
  <line x1="8" y1="46" x2="136" y2="46" stroke="#1f2933" stroke-width="2.5" stroke-linecap="round"/>
  <line x1="30" y1="50" x2="42" y2="50" stroke="#ffffff" stroke-width="2" stroke-linecap="round"/>
  <line x1="70" y1="50" x2="82" y2="50" stroke="#ffffff" stroke-width="2" stroke-linecap="round"/>
  <line x1="108" y1="50" x2="120" y2="50" stroke="#ffffff" stroke-width="2" stroke-linecap="round"/>
  <rect x="34" y="26" width="28" height="20" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <line x1="48" y1="36" x2="48" y2="55" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M48,62 L44.5,54 L51.5,54 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="54" y="54.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="58" y1="46" x2="58" y2="27" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M58,20 L61.5,28 L54.5,28 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="64" y="7.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{N}$</div></foreignObject>
  <line x1="70" y1="36" x2="105" y2="36" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="106" y1="36" x2="98" y2="40.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="106" y1="36" x2="98" y2="31.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="112" y="29.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  </g>
  <line x1="14" y1="1312" x2="30" y2="1312" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1208" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1218.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{liukuu karhealla pinnalla}$</div></foreignObject>
  <line x1="40" y1="1248" x2="362" y2="1248" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1254" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{liukukitka}$</div></foreignObject>
  <rect x="238" y="1252" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="1255" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\mu = \mu N$</div></foreignObject>
  <rect x="40" y="1282" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1286) scale(1.6)">
  <line x1="8" y1="46" x2="136" y2="46" stroke="#1f2933" stroke-width="2.5" stroke-linecap="round"/>
  <line x1="12" y1="47" x2="7" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="21" y1="47" x2="16" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="30" y1="47" x2="25" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="39" y1="47" x2="34" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="48" y1="47" x2="43" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="57" y1="47" x2="52" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="66" y1="47" x2="61" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="75" y1="47" x2="70" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="84" y1="47" x2="79" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="93" y1="47" x2="88" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="102" y1="47" x2="97" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="111" y1="47" x2="106" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="120" y1="47" x2="115" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="129" y1="47" x2="124" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <rect x="64" y="26" width="28" height="20" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <line x1="78" y1="36" x2="78" y2="55" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M78,62 L74.5,54 L81.5,54 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="84" y="54.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="88" y1="46" x2="88" y2="27" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M88,20 L91.5,28 L84.5,28 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="94" y="7.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{N}$</div></foreignObject>
  <line x1="63" y1="46" x2="43" y2="46" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M36,46 L44,42.5 L44,49.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="27.5" y="26.5" width="25" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{F}_{\mu}$</div></foreignObject>
  <line x1="14" y1="10" x2="47" y2="10" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="48" y1="10" x2="40" y2="14.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="48" y1="10" x2="40" y2="5.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="54" y="3.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  </g>
  <line x1="14" y1="1534" x2="30" y2="1534" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1430" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1440.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{pysyy paikallaan vaikka vedetään}$</div></foreignObject>
  <line x1="40" y1="1470" x2="362" y2="1470" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1476" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lepokitka}$</div></foreignObject>
  <rect x="238" y="1474" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="1477" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F \le F_{\mu_0}$</div></foreignObject>
  <rect x="40" y="1504" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1508) scale(1.6)">
  <line x1="8" y1="46" x2="136" y2="46" stroke="#1f2933" stroke-width="2.5" stroke-linecap="round"/>
  <line x1="12" y1="47" x2="7" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="21" y1="47" x2="16" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="30" y1="47" x2="25" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="39" y1="47" x2="34" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="48" y1="47" x2="43" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="57" y1="47" x2="52" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="66" y1="47" x2="61" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="75" y1="47" x2="70" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="84" y1="47" x2="79" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="93" y1="47" x2="88" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="102" y1="47" x2="97" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="111" y1="47" x2="106" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="120" y1="47" x2="115" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="129" y1="47" x2="124" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <rect x="56" y="26" width="28" height="20" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <line x1="70" y1="36" x2="70" y2="55" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M70,62 L66.5,54 L73.5,54 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="76" y="54.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="80" y1="46" x2="80" y2="27" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M80,20 L83.5,28 L76.5,28 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="86" y="7.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{N}$</div></foreignObject>
  <line x1="85" y1="36" x2="108" y2="36" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M115,36 L107,39.5 L107,32.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="121" y="29.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <line x1="55" y1="46" x2="32" y2="46" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M25,46 L33,42.5 L33,49.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="25.5" y="26.5" width="25" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{F}_{\mu}$</div></foreignObject>
  </g>
  <line x1="14" y1="1778" x2="30" y2="1778" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1652" width="342" height="252" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1662.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{alkaa juuri liukua}$</div></foreignObject>
  <line x1="40" y1="1692" x2="362" y2="1692" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1698" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{täysin kehittynyt}$</div></foreignObject>
  <foreignObject x="44" y="1720" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{lepokitka}$</div></foreignObject>
  <foreignObject x="44" y="1742" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{eli lähtökitka}$</div></foreignObject>
  <rect x="238" y="1696" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="1699" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_{\mu_0} = \mu_0 N$</div></foreignObject>
  <rect x="40" y="1770" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1774) scale(1.6)">
  <line x1="8" y1="46" x2="136" y2="46" stroke="#1f2933" stroke-width="2.5" stroke-linecap="round"/>
  <line x1="12" y1="47" x2="7" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="21" y1="47" x2="16" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="30" y1="47" x2="25" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="39" y1="47" x2="34" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="48" y1="47" x2="43" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="57" y1="47" x2="52" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="66" y1="47" x2="61" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="75" y1="47" x2="70" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="84" y1="47" x2="79" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="93" y1="47" x2="88" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="102" y1="47" x2="97" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="111" y1="47" x2="106" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="120" y1="47" x2="115" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="129" y1="47" x2="124" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <rect x="56" y="26" width="28" height="20" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <line x1="70" y1="36" x2="70" y2="55" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M70,62 L66.5,54 L73.5,54 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="76" y="54.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="80" y1="46" x2="80" y2="27" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M80,20 L83.5,28 L76.5,28 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="86" y="7.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{N}$</div></foreignObject>
  <line x1="85" y1="36" x2="116" y2="36" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M123,36 L115,39.5 L115,32.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="129" y="29.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <line x1="55" y1="46" x2="24" y2="46" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M17,46 L25,42.5 L25,49.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="18.5" y="26.5" width="31" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{F}_{\mu_0}$</div></foreignObject>
  </g>
  <line x1="14" y1="2022" x2="30" y2="2022" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1918" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1928.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{putoaa, ilmanvastus, nopeus tasaantuu}$</div></foreignObject>
  <line x1="40" y1="1958" x2="362" y2="1958" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1964" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{voimat tasapainossa}$</div></foreignObject>
  <rect x="238" y="1962" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="1965" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\text{v} = G$</div></foreignObject>
  <rect x="40" y="1992" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1996) scale(1.6)">
  <rect x="59" y="26" width="26" height="20" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <line x1="72" y1="36" x2="72" y2="55" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M72,62 L68.5,54 L75.5,54 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="78" y="55.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="80" y1="26" x2="80" y2="9" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M80,2 L83.5,10 L76.5,10 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="86" y="1.5" width="25" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{F}_{\text{v}}$</div></foreignObject>
  <line x1="112" y1="14" x2="112" y2="49" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="112" y1="50" x2="107.5" y2="42" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="112" y1="50" x2="116.5" y2="42" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="118" y="43.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  </g>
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
