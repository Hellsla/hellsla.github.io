# Newtonin lait ja voimakuvio

> **Miksi** auto saa peräkärryn liikkeelle, vaikka kärry vetää autoa taaksepäin yhtä suurella voimalla kuin auto vetää kärryä eteenpäin?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Kuvitus: syksyinen iltapäivä järven rannalla. Etualan tiellä punainen henkilöauto vetää perässään pientä peräkärryä, jossa on polttopuita. Auto ja kärry on yhdistetty vetoaisalla. Tien takana on järvi ja sen toisella rannalla metsää, tien varressa koivuja ja kuusia." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-voimat-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Ydinajatus

Kaikki tämän tunnin tehtävät ratkaistaan samalla tavalla: **ensin voimakuvio, sitten liikeyhtälö**. Valitse kappale, luettele sen vuorovaikutukset ja piirrä jokaisesta yksi voima. Kappale on voimakuviossa suorakulmio, ja jokainen voima lähtee vaikutuskohdastaan. Valitse sitten akselit ja kirjoita Newtonin toinen laki kunkin akselin suuntaan. Kokeessa voimakuvion pisteet menetetään puuttuvasta, ylimääräisestä tai väärään suuntaan piirretystä voimasta.

<svg data-fig="kartta" viewBox="0 0 380 1384" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Aloita voimakuviosta ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin vieressä on pieni tilannekuva. Vakionopeus tai levossa: kiihtyvyys on nolla, joten voimien summa on nolla. Kuvassa laatikko liikkuu tasaisella nopeudella oikealle; paino ja tukivoima ovat yhtä pitkät. Lähtee levosta tai kiihtyy: voimien summa on massa kertaa kiihtyvyys. Kuvassa laatikkoa vedetään oikealle voimalla, joka on kitkaa suurempi, ja kiihtyvyys osoittaa oikealle. Tanko tai vipu pysyy paikallaan: myös momenttien summa on nolla. Kuvassa lankku lepää kolmion muotoisen tukipisteen päällä; vasemmalla lähellä tukipistettä on painava kappale ja oikealla kaukana kevyt kappale, painot G yksi ja G kaksi nuolina ja etäisyydet tukipisteestä r yksi ja r kaksi merkittyinä. Kaksi kappaletta köydellä: oma liikeyhtälö kummallekin kappaleelle. Kuvassa massat m yksi ja m kaksi on yhdistetty köydellä, köyden voimat T yksi ja T kaksi osoittavat köyttä pitkin ja oikeaa kappaletta vedetään voimalla F, kiihtyvyys oikealle. Kitkaton pinta: ei kitkavoimaa. Kuvassa laatikko liukuu jäällä oikealle, ja vain paino ja tukivoima vaikuttavat. Liukuu karhealla pinnalla: liukukitka on kitkakerroin kertaa tukivoima. Kuvassa laatikko liukuu karhealla pinnalla oikealle ja liukukitka osoittaa vasemmalle. Pysyy paikallaan vaikka vedetään: lepokitka, enintään lähtökitkan suuruinen. Kuvassa laatikkoa vedetään oikealle voimalla F ja lepokitka vasemmalle on yhtä suuri. Alkaa juuri liukua: täysin kehittynyt lepokitka eli lähtökitka on lepokitkakerroin kertaa tukivoima. Kuvassa vetävä voima ja lähtökitka ovat suurimmillaan ja yhtä suuret. Putoaa, ilmanvastus ja nopeus tasaantuu: voimat ovat tasapainossa ja ilmanvastus on yhtä suuri kuin paino. Kuvassa putoavaan kappaleeseen vaikuttaa alas paino ja ylös yhtä suuri ilmanvastus, nopeus osoittaa alas." style="max-width:100%;font-size:21px">
  <line x1="14" y1="80" x2="14" y2="1313" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="8" y="8" width="364" height="72" rx="12" fill="#f1dfb5" stroke="#d9b26a" stroke-width="2.5"/>
  <foreignObject x="25" y="21.5" width="330" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:21px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="20" y="52" width="340" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$\text{voimakuvio ensin, sitten tunnusmerkki}$</div></foreignObject>
  <line x1="14" y1="161" x2="30" y2="161" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="98" width="342" height="126" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="108.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{vakionopeus tai levossa}$</div></foreignObject>
  <line x1="40" y1="138" x2="362" y2="138" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="144" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ a = 0$</div></foreignObject>
  <rect x="44" y="190" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="193" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\overline{F} = \overline{0}$</div></foreignObject>
  <rect x="218" y="144" width="144" height="74" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(218,144)">
  <line x1="8" y1="46" x2="136" y2="46" stroke="#1f2933" stroke-width="2.5" stroke-linecap="round"/>
  <rect x="34" y="26" width="28" height="20" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <line x1="48" y1="36" x2="48" y2="55" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M48,62 L44.5,54 L51.5,54 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="54" y="52" width="24" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:15px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="58" y1="46" x2="58" y2="27" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M58,20 L61.5,28 L54.5,28 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="64" y="5" width="24" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:15px;color:#c92a2a">$\overline{N}$</div></foreignObject>
  <line x1="70" y1="36" x2="105" y2="36" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="106" y1="36" x2="98" y2="40.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="106" y1="36" x2="98" y2="31.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="112" y="27" width="24" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:15px;color:#1971c2">$\overline{v}$</div></foreignObject>
  </g>
  <line x1="14" y1="301" x2="30" y2="301" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="238" width="342" height="126" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="248.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{lähtee levosta tai kiihtyy}$</div></foreignObject>
  <line x1="40" y1="278" x2="362" y2="278" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="284" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ a \neq 0$</div></foreignObject>
  <rect x="44" y="330" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="333" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\overline{F} = m\overline{a}$</div></foreignObject>
  <rect x="218" y="284" width="144" height="74" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(218,284)">
  <line x1="8" y1="46" x2="136" y2="46" stroke="#1f2933" stroke-width="2.5" stroke-linecap="round"/>
  <rect x="48" y="26" width="28" height="20" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <line x1="62" y1="36" x2="62" y2="55" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M62,62 L58.5,54 L65.5,54 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="68" y="52" width="24" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:15px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="72" y1="46" x2="72" y2="27" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M72,20 L75.5,28 L68.5,28 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="78" y="5" width="24" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:15px;color:#c92a2a">$\overline{N}$</div></foreignObject>
  <line x1="77" y1="36" x2="112" y2="36" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M119,36 L111,39.5 L111,32.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="124" y="27" width="24" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:15px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <line x1="47" y1="46" x2="32" y2="46" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M25,46 L33,42.5 L33,49.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="20.5" y="49" width="31" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:15px;color:#c92a2a">$\overline{F}_{\mu}$</div></foreignObject>
  <line x1="8" y1="8" x2="39" y2="8" stroke="#e8590c" stroke-width="2" stroke-linecap="butt"/>
  <line x1="40" y1="8" x2="32" y2="12.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="40" y1="8" x2="32" y2="3.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="46" y="-1" width="24" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:15px;color:#e8590c">$\overline{a}$</div></foreignObject>
  </g>
  <line x1="14" y1="441" x2="30" y2="441" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="378" width="342" height="126" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="388.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{tanko tai vipu pysyy paikallaan}$</div></foreignObject>
  <line x1="40" y1="418" x2="362" y2="418" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="424" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{myös momentit}$</div></foreignObject>
  <rect x="44" y="470" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="473" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma M = 0$</div></foreignObject>
  <rect x="218" y="424" width="144" height="74" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(218,424)">
  <rect x="10" y="30" width="124" height="6" rx="1" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <path d="M62,36 L50,54 L74,54 Z" fill="#a97a35" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <circle cx="62" cy="33" r="3.5" fill="#1f2933"/>
  <rect x="27" y="18" width="22" height="12" rx="2" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <rect x="103" y="18" width="14" height="12" rx="2" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <line x1="38" y1="24" x2="38" y2="43" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M38,50 L34.5,42 L41.5,42 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="2" y="37" width="31" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:15px;color:#c92a2a">$\overline{G}_1$</div></foreignObject>
  <line x1="110" y1="24" x2="110" y2="30" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M110,37 L106.5,29 L113.5,29 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="104.5" y="36" width="31" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:15px;color:#c92a2a">$\overline{G}_2$</div></foreignObject>
  <line x1="38" y1="57" x2="62" y2="57" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="38" y1="53" x2="38" y2="61" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="62" y1="53" x2="62" y2="61" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="38" y="57" width="24" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:15px;color:#6b7480">$r_1$</div></foreignObject>
  <line x1="62" y1="57" x2="110" y2="57" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="62" y1="53" x2="62" y2="61" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="110" y1="53" x2="110" y2="61" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="74" y="57" width="24" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:15px;color:#6b7480">$r_2$</div></foreignObject>
  </g>
  <line x1="14" y1="581" x2="30" y2="581" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="518" width="342" height="126" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="528.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{kaksi kappaletta köydellä}$</div></foreignObject>
  <line x1="40" y1="558" x2="362" y2="558" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="564" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{yhtälö kummallekin}$</div></foreignObject>
  <rect x="44" y="610" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="613" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma F_i = m_i a_i$</div></foreignObject>
  <rect x="218" y="564" width="144" height="74" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(218,564)">
  <line x1="8" y1="48" x2="136" y2="48" stroke="#1f2933" stroke-width="2.5" stroke-linecap="round"/>
  <rect x="14" y="30" width="24" height="18" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <rect x="80" y="26" width="32" height="22" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <foreignObject x="15" y="34" width="22" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:15px">$m_1$</div></foreignObject>
  <foreignObject x="85" y="35" width="22" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:15px">$m_2$</div></foreignObject>
  <line x1="38" y1="38" x2="80" y2="38" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="38" y1="38" x2="51" y2="38" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M58,38 L50,41.5 L50,34.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <line x1="80" y1="38" x2="67" y2="38" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M60,38 L68,34.5 L68,41.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="28.5" y="14" width="31" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:15px;color:#c92a2a">$\overline{T}_1$</div></foreignObject>
  <foreignObject x="60.5" y="14" width="31" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:15px;color:#c92a2a">$\overline{T}_2$</div></foreignObject>
  <line x1="112" y1="38" x2="129" y2="38" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M136,38 L128,41.5 L128,34.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="112" y="15" width="24" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:15px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <line x1="30" y1="4" x2="65" y2="4" stroke="#e8590c" stroke-width="2" stroke-linecap="butt"/>
  <line x1="66" y1="4" x2="58" y2="8.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="66" y1="4" x2="58" y2="-0.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="72" y="-5" width="24" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:15px;color:#e8590c">$\overline{a}$</div></foreignObject>
  </g>
  <line x1="14" y1="721" x2="30" y2="721" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="658" width="342" height="126" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="668.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{kitkaton pinta}$</div></foreignObject>
  <line x1="40" y1="698" x2="362" y2="698" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="704" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{ei kitkavoimaa}$</div></foreignObject>
  <rect x="44" y="750" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="753" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\mu = 0$</div></foreignObject>
  <rect x="218" y="704" width="144" height="74" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(218,704)">
  <rect x="8" y="46" width="128" height="8" rx="3" fill="#dbeaf5"/>
  <line x1="8" y1="46" x2="136" y2="46" stroke="#1f2933" stroke-width="2.5" stroke-linecap="round"/>
  <line x1="30" y1="50" x2="42" y2="50" stroke="#ffffff" stroke-width="2" stroke-linecap="round"/>
  <line x1="70" y1="50" x2="82" y2="50" stroke="#ffffff" stroke-width="2" stroke-linecap="round"/>
  <line x1="108" y1="50" x2="120" y2="50" stroke="#ffffff" stroke-width="2" stroke-linecap="round"/>
  <rect x="34" y="26" width="28" height="20" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <line x1="48" y1="36" x2="48" y2="55" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M48,62 L44.5,54 L51.5,54 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="54" y="52" width="24" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:15px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="58" y1="46" x2="58" y2="27" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M58,20 L61.5,28 L54.5,28 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="64" y="5" width="24" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:15px;color:#c92a2a">$\overline{N}$</div></foreignObject>
  <line x1="70" y1="36" x2="105" y2="36" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="106" y1="36" x2="98" y2="40.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="106" y1="36" x2="98" y2="31.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="112" y="27" width="24" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:15px;color:#1971c2">$\overline{v}$</div></foreignObject>
  </g>
  <line x1="14" y1="861" x2="30" y2="861" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="798" width="342" height="126" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="808.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{liukuu karhealla pinnalla}$</div></foreignObject>
  <line x1="40" y1="838" x2="362" y2="838" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="844" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{liukukitka}$</div></foreignObject>
  <rect x="44" y="890" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="893" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\mu = \mu N$</div></foreignObject>
  <rect x="218" y="844" width="144" height="74" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(218,844)">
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
  <foreignObject x="84" y="52" width="24" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:15px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="88" y1="46" x2="88" y2="27" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M88,20 L91.5,28 L84.5,28 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="94" y="5" width="24" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:15px;color:#c92a2a">$\overline{N}$</div></foreignObject>
  <line x1="63" y1="46" x2="43" y2="46" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M36,46 L44,42.5 L44,49.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="24.5" y="24" width="31" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:15px;color:#c92a2a">$\overline{F}_{\mu}$</div></foreignObject>
  <line x1="14" y1="10" x2="47" y2="10" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="48" y1="10" x2="40" y2="14.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="48" y1="10" x2="40" y2="5.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="54" y="1" width="24" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:15px;color:#1971c2">$\overline{v}$</div></foreignObject>
  </g>
  <line x1="14" y1="1001" x2="30" y2="1001" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="938" width="342" height="126" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="948.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{pysyy paikallaan vaikka vedetään}$</div></foreignObject>
  <line x1="40" y1="978" x2="362" y2="978" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="984" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lepokitka}$</div></foreignObject>
  <rect x="44" y="1030" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="1033" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F \le F_{\mu_0}$</div></foreignObject>
  <rect x="218" y="984" width="144" height="74" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(218,984)">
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
  <foreignObject x="76" y="52" width="24" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:15px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="80" y1="46" x2="80" y2="27" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M80,20 L83.5,28 L76.5,28 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="86" y="5" width="24" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:15px;color:#c92a2a">$\overline{N}$</div></foreignObject>
  <line x1="85" y1="36" x2="108" y2="36" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M115,36 L107,39.5 L107,32.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="121" y="27" width="24" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:15px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <line x1="55" y1="46" x2="32" y2="46" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M25,46 L33,42.5 L33,49.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="22.5" y="24" width="31" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:15px;color:#c92a2a">$\overline{F}_{\mu}$</div></foreignObject>
  </g>
  <line x1="14" y1="1157" x2="30" y2="1157" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1078" width="342" height="158" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1088.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{alkaa juuri liukua}$</div></foreignObject>
  <line x1="40" y1="1118" x2="362" y2="1118" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1124" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{täysin kehittynyt}$</div></foreignObject>
  <foreignObject x="44" y="1146" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{lepokitka}$</div></foreignObject>
  <foreignObject x="44" y="1168" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{eli lähtökitka}$</div></foreignObject>
  <rect x="44" y="1208" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="1211" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_{\mu_0} = \mu_0 N$</div></foreignObject>
  <rect x="218" y="1124" width="144" height="74" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(218,1124)">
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
  <foreignObject x="76" y="52" width="24" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:15px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="80" y1="46" x2="80" y2="27" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M80,20 L83.5,28 L76.5,28 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="86" y="5" width="24" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:15px;color:#c92a2a">$\overline{N}$</div></foreignObject>
  <line x1="85" y1="36" x2="116" y2="36" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M123,36 L115,39.5 L115,32.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="129" y="27" width="24" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:15px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <line x1="55" y1="46" x2="24" y2="46" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M17,46 L25,42.5 L25,49.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="14.5" y="24" width="39" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:15px;color:#c92a2a">$\overline{F}_{\mu_0}$</div></foreignObject>
  </g>
  <line x1="14" y1="1313" x2="30" y2="1313" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1250" width="342" height="126" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1260.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{putoaa, ilmanvastus, nopeus tasaantuu}$</div></foreignObject>
  <line x1="40" y1="1290" x2="362" y2="1290" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1296" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{voimat tasapainossa}$</div></foreignObject>
  <rect x="44" y="1342" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="1345" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\text{v} = G$</div></foreignObject>
  <rect x="218" y="1296" width="144" height="74" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(218,1296)">
  <rect x="59" y="26" width="26" height="20" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <line x1="72" y1="36" x2="72" y2="55" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M72,62 L68.5,54 L75.5,54 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="78" y="53" width="24" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:15px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="80" y1="26" x2="80" y2="9" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M80,2 L83.5,10 L76.5,10 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="86" y="-1" width="31" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:15px;color:#c92a2a">$\overline{F}_{\text{v}}$</div></foreignObject>
  <line x1="112" y1="14" x2="112" y2="49" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="112" y1="50" x2="107.5" y2="42" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="112" y1="50" x2="116.5" y2="42" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="118" y="41" width="24" height="18" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:15px;color:#1971c2">$\overline{v}$</div></foreignObject>
  </g>
</svg>

Alun kysymyksen ratkaisee kappaleen valinta. Auto ja kärry vaikuttavat toisiinsa yhtä suurilla voimilla, mutta voimat vaikuttavat **eri kappaleisiin**, joten ne eivät kumoa toisiaan. Kärryn liikkeen ratkaisevat vain kärryyn vaikuttavat voimat: kiihdytettäessä vetoaisa vetää sitä eteenpäin enemmän kuin vierimisvastus jarruttaa.

```pysahdy
Auto vetää kärryä eteenpäin ja kärry autoa taaksepäin yhtä suurella voimalla. Miksi nämä voimat eivät kumoa toisiaan?
---
Ne vaikuttavat eri kappaleisiin. Kärryn liikkeen ratkaisevat vain kärryyn vaikuttavat voimat.
```

## Kaava: Newtonin lait ja voimat

### Newtonin lait

```kaavat
\Sigma\overline{F} = \overline{0} \ \Leftrightarrow\ \overline{v} = \text{vakio}
Newtonin 2. laki (dynamiikan peruslaki) :: \Sigma\overline{F} = m\overline{a}
\overline{F}_{AB} = -\overline{F}_{BA}
```

missä $\Sigma\overline{F}$ on kappaleeseen vaikuttavien voimien summa ($\text{N}$), $m$ massa ($\text{kg}$), $\overline{a}$ kiihtyvyys ($\text{m/s}^2$) ja $\overline{F}_{AB}$ voima, jolla A vaikuttaa B:hen. Laskussa toinen laki kirjoitetaan komponenteittain, $\Sigma F_x = ma_x$ ja $\Sigma F_y = ma_y$, ja vinon voiman komponentit ovat $F\cos\alpha$ ja $F\sin\alpha$. Kokonaisvoima osoittaa kiihtyvyyden suuntaan, ei aina nopeuden suuntaan.

```pysahdy
Kappale jarruttaa suoralla tiellä. Mihin suuntaan siihen vaikuttavien voimien summa osoittaa?
---
Kiihtyvyyden suuntaan eli nyt liikettä vastaan. Kokonaisvoima ei aina osoita nopeuden suuntaan.
```

### Paino, kitka ja rinne

```kaavat
kappaleeseen vaikuttava painovoima Maan pinnalla :: \overline{G} = m\overline{g}
liukukitka :: F_\mu = \mu N
lähtökitka, eli täysin kehittynyt lepokitka :: F_{\mu_0} = \mu_0 N
```

missä $\overline{g}$ on putoamiskiihtyvyys, $g = 9{,}81\,\text{m/s}^2$, joten painon suuruus on $G = mg$, $N$ on tukivoima ($\text{N}$), $\mu$ liukukitkakerroin ja $\mu_0$ lepokitkakerroin. Lepokitka on vain niin suuri kuin tilanne vaatii, enintään lähtökitkan $F_{\mu_0}$ suuruinen, ja se vastustaa pintojen liukumista toistensa suhteen, ei aina liikettä. Kaavat ovat kuivien pintojen kokeellisia malleja. Voimakuvioissa $\overline{F}_\mu$ tarkoittaa kumpaa tahansa kitkaa, lepo- tai liukukitkaa.

Rinteessä, jonka kaltevuuskulma on $\alpha$, painon komponentit ovat $G_x = mg\sin\alpha$ rinnettä alas ja $G_y = mg\cos\alpha$ rinnettä kohti. Kun pintaa vastaan kohtisuorassa vaikuttavat vain paino ja tukivoima, $N = mg\cos\alpha$. Komponentit eivät ole uusia voimia: ne piirretään katkoviivoin ja korvaavat painon laskussa.

<svg data-fig="kalteva" viewBox="0 0 600 380" role="img" aria-label="Kaksi kuvaa. Vasemmalla tilannekuva: muovipulkka liukuu lumista rinnettä alas vasemmalle. Rinne nousee oikealle kulmassa alfa vaakatasoon nähden. Pulkan yllä sininen nopeusnuoli ja oranssi kiihtyvyysnuoli osoittavat rinnettä alas. Oikealla pulkan voimakuvio, pulkka rinteen suuntaisesti kallistettuna suorakulmiona: paino G keskipisteestä suoraan alas, tukivoima N alapinnasta kohtisuoraan rinteestä ulospäin ja liukukitka F myy alapinnan ylemmästä kulmasta rinnettä ylös. Painon komponentit on piirretty katkoviivoin keskipisteestä: G x rinnettä alas ja G y kohtisuoraan rinnettä kohti. Komponentti G y on yhtä pitkä kuin tukivoima, ja G x on selvästi pidempi kuin kitka, joten voimien summa osoittaa rinnettä alas. Nuolten pituudet ovat mittakaavassa." style="max-width:100%;font-size:28px">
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
Kappale liukuu rinnettä, jonka kaltevuuskulma on $\alpha$, ja pintaa vastaan kohtisuorassa vaikuttavat vain paino ja tukivoima. Mikä on tukivoiman suuruus?
---
$N = mg\cos\alpha$, sillä tukivoima kumoaa painon pintaa vastaan kohtisuoran komponentin $G_y$. Se on pienempi kuin $mg$.
```

### Kytketyt kappaleet ja ilmanvastus

Kytketyille kappaleille piirretään kullekin oma voimakuvio ja kirjoitetaan oma liikeyhtälö. Kevyt, venymätön lanka ja kevyt, kitkaton väkipyörä antavat kappaleille saman kiihtyvyyden suuruuden ja samansuuruiset jännitysvoimat. Ilmanvastus $\overline{F}_\text{v}$ osoittaa nopeutta vastaan ja kasvaa nopeuden kasvaessa. Rajanopeudella kiihtyvyys on nolla, joten $F_\text{v} = G$.

## Yleisiä virheitä {Virheet}

- **Liikkeen suuntainen voima.** Liukuvaan kappaleeseen ei vaikuta mikään eteenpäin. Jokaisella voimalla on aiheuttaja, toinen kappale.
- **Voima ja vastavoima samassa kuviossa.** Ne vaikuttavat eri kappaleisiin eivätkä kumoa toisiaan.
- **$N = mg$ aina.** Rinteessä, vinossa vedossa ja kiihtyvässä hississä tukivoima on eri suuri kuin paino.
- **$F_\mu = \mu_0 N$ levossa.** Levossa kitka on vain niin suuri kuin tilanne vaatii; $\mu_0 N$ on sen yläraja.
- **Kytketyt: $T = m_2 g$.** Kun riippuva kappale kiihtyy alas, langan jännitysvoima on painoa pienempi.
- **Komponentit voimien lisäksi.** Jos sekä paino että sen komponentit ovat laskussa, paino tulee laskettua kahteen kertaan.

## Kertaa tarvittaessa {Kertaa}

- Ensimmäinen ja kolmas laki: [*Vuorovaikutus ja voima: Newtonin ensimmäinen ja kolmas laki*](fy4-3.html). Toinen laki: [*Newtonin toinen laki*](fy4-4.html).
- Voimakuvion kahdeksan vaihetta ja komponentit: [*Voimakuvio ja voimien yhteisvaikutus*](fy4-5.html).
- Paino, lepo- ja liukukitka ja rinne: [*Paino, kitka ja kalteva taso*](fy4-6.html).
- Lanka ja väkipyörä: [*Liikeyhtälö kytketyille kappaleille*](fy4-13.html). Rajanopeus: [*Ilmanvastus ja putoaminen ilmassa*](fy4-14.html).
