# Paine, kaasut ja lämpövoimakone

> **Miksi** auton renkaiden paine pitää tarkistaa, kun tulee kova pakkanen, vaikka renkaista ei ole vuotanut ilmaa?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Kuvitus: pakkasaamu pihalla. Vasemmalla on autotalli. Sen ovi on auki, ja sisällä palaa lämmin valo. Seinällä roikkuu paineilmaletku. Pihalla seisoo auto, joka on ollut ulkona koko yön. Sen katolla ja ikkunoissa on huurretta eli ohutta jäätä. Autotallin ulkoseinällä on lämpömittari, ja sen punainen pylväs on matalalla. Taustalla on lumisia kuusia ja vaalea aamutaivas." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-kaasut-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Ydinajatus

Tämän tunnin tehtävissä on yksi tärkeä suure: **paine on pintaa vastaan kohtisuora voima jaettuna pinta-alalla**. Kohtisuora tarkoittaa, että voima osoittaa suoraan pintaa kohti, suorassa kulmassa. Nesteessä paine syntyy siitä, että yläpuolella oleva neste painaa. Siksi paine kasvaa, kun syvyys kasvaa. Kaasussa paine syntyy siitä, että hiukkaset törmäävät astian seinämiin. Siksi kaasun paine riippuu kaasun määrästä, tilavuudesta ja lämpötilasta. Kun kaasun paine työntää mäntää, kaasu tekee työtä. Näin lämpövoimakone muuttaa osan lämmöstä työksi.

Kokeen kaasutehtävissä tarvitaan kaksi tarkistusta ennen kuin sijoitat luvut. **Lämpötilan on oltava kelvineinä.** Kaasulait ovat verrannollisuuksia, ja ne alkavat absoluuttisesta nollapisteestä. **Paineen on oltava kokonaispaine.** Painemittari näyttää yleensä vain ylipaineen eli sen, kuinka paljon paine on ilmanpainetta suurempi. Kaasun hiukkaset tuottavat kuitenkin koko paineen.

<svg data-fig="kartta" viewBox="0 0 380 2180" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Aloita tilanteesta ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin alla on tilannekuva. Voima jakautuu pinta-alalle: paine on voima jaettuna pinta-alalla. Kuvassa levyä, jonka pinta-ala on A, painaa voima F alas. Syvyys nesteessä: nesteen paine on tiheys kertaa putoamiskiihtyvyys kertaa syvyys. Kuvassa on nestesäiliö, jonka nesteen tiheys on rho ja syvyys pinnasta h. Syvyys ja ilmanpaine: kokonaispaine on pinnan paine, yleensä ilmanpaine, plus nesteen paine. Kuvassa nesteen pintaa painaa ilmanpaine p nolla ja syvyys on h. Ainemäärä tiedossa: käytä tilanyhtälöä, paine kertaa tilavuus on ainemäärä kertaa kaasuvakio kertaa lämpötila. Kuvassa on astia, jossa on kaasua, ja kaasun suureet p, V, T ja n. Tila muuttuu, ainemäärä ei: kirjoita kaksi tilaa, paineen ja tilavuuden tulo jaettuna lämpötilalla on sama alussa ja lopussa. Kuvassa kaasu siirtyy tilasta yksi tilaan kaksi, ja kummallakin on p, V ja T. Lämpötila celsiusasteina: muunna kelvineiksi lisäämällä 273,15. Kuvassa on lämpömittari, jonka lukema theta on celsiusasteina ja josta saadaan lämpötila T kelvineinä. Paine vakio, tilavuus muuttuu: työn suuruus on paine kertaa tilavuuden muutoksen suuruus. Kuvassa kaasun mäntä siirtyy ja tilavuus muuttuu määrän delta V vakiopaineessa p. Sisäenergia muuttuu: lämpöopin ensimmäinen pääsääntö, sisäenergian muutos on lämpö plus työ. Kuvassa kaasuun tuodaan lämpöä Q ja mäntä tekee siihen työtä W. Kone ottaa lämmön ja tekee työn: lämpövoimakoneen hyötysuhde on työ jaettuna otetulla lämmöllä. Kuvassa kone ottaa lämmön Q yksi, tekee työn W ja luovuttaa lämmön Q kaksi." style="max-width:100%;font-size:21px">
  <line x1="14" y1="80" x2="14" y2="2068" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="8" y="8" width="364" height="72" rx="12" fill="#f1dfb5" stroke="#d9b26a" stroke-width="2.5"/>
  <foreignObject x="25" y="21.5" width="330" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:21px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="20" y="52" width="340" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$\text{tilanne ensin, sitten tunnusmerkki}$</div></foreignObject>
  <line x1="14" y1="202" x2="30" y2="202" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="98" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="108.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{voima jakautuu pinta-alalle}$</div></foreignObject>
  <line x1="40" y1="138" x2="362" y2="138" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="144" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{paine}$</div></foreignObject>
  <rect x="238" y="142" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="145" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p = F/A$</div></foreignObject>
  <rect x="40" y="172" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,176) scale(1.6)">
  <rect x="46" y="40" width="52" height="14" rx="1" fill="#adb5bd" stroke="#1f2933" stroke-width="2"/>
  <line x1="72" y1="8" x2="72" y2="31" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M72,38 L68.5,30 L75.5,30 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="82" y="11.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <foreignObject x="65" y="56.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$A$</div></foreignObject>
  </g>
  <line x1="14" y1="424" x2="30" y2="424" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="320" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="330.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{syvyys nesteessä}$</div></foreignObject>
  <line x1="40" y1="360" x2="362" y2="360" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="366" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{nesteen paine}$</div></foreignObject>
  <rect x="238" y="364" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="367" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p = \rho g h$</div></foreignObject>
  <rect x="40" y="394" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,398) scale(1.6)">
  <path d="M30,14 L30,60 L114,60 L114,14" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <rect x="31" y="26" width="82" height="33" fill="#cfe5f5"/>
  <line x1="30" y1="26" x2="114" y2="26" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="122" y1="26" x2="122" y2="52" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="118" y1="26" x2="126" y2="26" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="118" y1="52" x2="126" y2="52" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="129" y="32.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$h$</div></foreignObject>
  <circle cx="72" cy="52" r="3" fill="#1f2933"/>
  <foreignObject x="47" y="35.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\rho$</div></foreignObject>
  </g>
  <line x1="14" y1="661" x2="30" y2="661" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="542" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="552.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{syvyys ja ilmanpaine}$</div></foreignObject>
  <line x1="40" y1="582" x2="362" y2="582" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="588" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kokonaispaine}$</div></foreignObject>
  <rect x="44" y="614" width="170" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="617" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p = p_0 + \rho g h$</div></foreignObject>
  <rect x="40" y="646" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,650) scale(1.6)">
  <path d="M30,14 L30,60 L114,60 L114,14" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <rect x="31" y="26" width="82" height="33" fill="#cfe5f5"/>
  <line x1="30" y1="26" x2="114" y2="26" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="122" y1="26" x2="122" y2="52" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="118" y1="26" x2="126" y2="26" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="118" y1="52" x2="126" y2="52" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="129" y="32.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$h$</div></foreignObject>
  <circle cx="72" cy="52" r="3" fill="#1f2933"/>
  <foreignObject x="47" y="35.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\rho$</div></foreignObject>
  <line x1="46" y1="2" x2="46" y2="21" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <line x1="46" y1="22" x2="41.5" y2="14" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="46" y1="22" x2="50.5" y2="14" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="72" y1="2" x2="72" y2="21" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <line x1="72" y1="22" x2="67.5" y2="14" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="72" y1="22" x2="76.5" y2="14" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="98" y1="2" x2="98" y2="21" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <line x1="98" y1="22" x2="93.5" y2="14" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="98" y1="22" x2="102.5" y2="14" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="7" y="5.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$p_0$</div></foreignObject>
  </g>
  <line x1="14" y1="898" x2="30" y2="898" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="794" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="804.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{ainemäärä (mol) tiedossa}$</div></foreignObject>
  <line x1="40" y1="834" x2="362" y2="834" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="840" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{tilanyhtälö}$</div></foreignObject>
  <rect x="238" y="838" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="841" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$pV = nRT$</div></foreignObject>
  <rect x="40" y="868" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,872) scale(1.6)">
  <rect x="22" y="12" width="66" height="50" rx="2" fill="none" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="63" cy="41" r="2.8" fill="#1971c2"/>
  <circle cx="50" cy="30" r="2.8" fill="#1971c2"/>
  <circle cx="37" cy="53" r="2.8" fill="#1971c2"/>
  <circle cx="74" cy="42" r="2.8" fill="#1971c2"/>
  <circle cx="61" cy="31" r="2.8" fill="#1971c2"/>
  <circle cx="48" cy="20" r="2.8" fill="#1971c2"/>
  <circle cx="35" cy="43" r="2.8" fill="#1971c2"/>
  <circle cx="72" cy="32" r="2.8" fill="#1971c2"/>
  <circle cx="59" cy="21" r="2.8" fill="#1971c2"/>
  <foreignObject x="112" y="9.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$p$</div></foreignObject>
  <foreignObject x="112" y="23.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$V$</div></foreignObject>
  <foreignObject x="112" y="37.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$T$</div></foreignObject>
  <foreignObject x="112" y="51.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$n$</div></foreignObject>
  </g>
  <line x1="14" y1="1135" x2="30" y2="1135" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1016" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1026.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{tila muuttuu, ainemäärä ei}$</div></foreignObject>
  <line x1="40" y1="1056" x2="362" y2="1056" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1062" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kaksi tilaa}$</div></foreignObject>
  <rect x="44" y="1088" width="180" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="1091" width="172" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p_1V_1/T_1 = p_2V_2/T_2$</div></foreignObject>
  <rect x="40" y="1120" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1124) scale(1.6)">
  <rect x="8" y="22" width="44" height="38" rx="2" fill="none" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="21" cy="51" r="2.8" fill="#1971c2"/>
  <circle cx="30" cy="30" r="2.8" fill="#1971c2"/>
  <circle cx="39" cy="31" r="2.8" fill="#1971c2"/>
  <circle cx="20" cy="32" r="2.8" fill="#1971c2"/>
  <circle cx="29" cy="33" r="2.8" fill="#1971c2"/>
  <foreignObject x="10" y="3.5" width="40" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$p_1V_1T_1$</div></foreignObject>
  <line x1="58" y1="41" x2="81" y2="41" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <line x1="82" y1="41" x2="74" y2="45.5" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="82" y1="41" x2="74" y2="36.5" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <rect x="92" y="28" width="44" height="32" rx="2" fill="none" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="127" cy="39" r="2.8" fill="#1971c2"/>
  <circle cx="108" cy="46" r="2.8" fill="#1971c2"/>
  <circle cx="117" cy="37" r="2.8" fill="#1971c2"/>
  <circle cx="126" cy="44" r="2.8" fill="#1971c2"/>
  <circle cx="107" cy="51" r="2.8" fill="#1971c2"/>
  <foreignObject x="94" y="9.5" width="40" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$p_2V_2T_2$</div></foreignObject>
  </g>
  <line x1="14" y1="1387" x2="30" y2="1387" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1268" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1278.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{lämpötila celsiusasteina}$</div></foreignObject>
  <line x1="40" y1="1308" x2="362" y2="1308" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1314" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{muunna kelvineiksi}$</div></foreignObject>
  <rect x="44" y="1340" width="190" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="1343" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$T = \theta + 273{,}15\,\text{K}$</div></foreignObject>
  <rect x="40" y="1372" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1376) scale(1.6)">
  <rect x="52" y="8" width="12" height="46" rx="6" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <circle cx="58" cy="58" r="8" fill="#c92a2a" stroke="#1f2933" stroke-width="2"/>
  <rect x="55" y="26" width="6" height="30" fill="#c92a2a"/>
  <line x1="66" y1="14" x2="74" y2="14" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="66" y1="24" x2="74" y2="24" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="66" y1="34" x2="74" y2="34" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="66" y1="44" x2="74" y2="44" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="36" y="15.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:11px">$\theta$</div></foreignObject>
  <foreignObject x="80" y="31.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$T$</div></foreignObject>
  <line x1="96" y1="37" x2="119" y2="37" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <line x1="120" y1="37" x2="112" y2="41.5" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="120" y1="37" x2="112" y2="32.5" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  </g>
  <line x1="14" y1="1624" x2="30" y2="1624" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1520" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1530.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{paine pysyy, tilavuus muuttuu}$</div></foreignObject>
  <line x1="40" y1="1560" x2="362" y2="1560" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1566" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{työn suuruus}$</div></foreignObject>
  <rect x="232" y="1564" width="130" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="236" y="1567" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$W = p\Delta V$</div></foreignObject>
  <rect x="40" y="1594" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1598) scale(1.6)">
  <path d="M18,14 L18,60 L100,60 L100,14" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <rect x="18" y="22" width="82" height="5" rx="1" fill="#adb5bd" stroke="#1f2933" stroke-width="2"/>
  <rect x="19" y="27" width="80" height="32" fill="#e7f0f9"/>
  <rect x="70" y="22" width="30" height="5" rx="1" fill="none" stroke="#6b7480" stroke-width="1.5" stroke-dasharray="3 2"/>
  <line x1="58" y1="4" x2="58" y2="19" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <line x1="58" y1="20" x2="53.5" y2="12" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="58" y1="20" x2="62.5" y2="12" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="66" y="1.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$p$</div></foreignObject>
  <line x1="108" y1="22" x2="108" y2="30" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="116" y="19.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$\Delta V$</div></foreignObject>
  </g>
  <line x1="14" y1="1846" x2="30" y2="1846" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1742" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1752.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{sisäenergia muuttuu}$</div></foreignObject>
  <line x1="40" y1="1782" x2="362" y2="1782" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1788" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{1. pääsääntö}$</div></foreignObject>
  <rect x="232" y="1786" width="130" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="236" y="1789" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Delta U = Q + W$</div></foreignObject>
  <rect x="40" y="1816" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1820) scale(1.6)">
  <rect x="24" y="24" width="66" height="36" rx="2" fill="none" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="65" cy="33" r="2.8" fill="#1971c2"/>
  <circle cx="52" cy="36" r="2.8" fill="#1971c2"/>
  <circle cx="39" cy="39" r="2.8" fill="#1971c2"/>
  <circle cx="76" cy="42" r="2.8" fill="#1971c2"/>
  <circle cx="63" cy="45" r="2.8" fill="#1971c2"/>
  <circle cx="50" cy="48" r="2.8" fill="#1971c2"/>
  <circle cx="37" cy="51" r="2.8" fill="#1971c2"/>
  <circle cx="74" cy="34" r="2.8" fill="#1971c2"/>
  <circle cx="61" cy="37" r="2.8" fill="#1971c2"/>
  <rect x="24" y="18" width="66" height="6" rx="1" fill="#adb5bd" stroke="#1f2933" stroke-width="2"/>
  <line x1="56" y1="2" x2="56" y2="9" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M56,16 L52.5,8 L59.5,8 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="66" y="1.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$W$</div></foreignObject>
  <line x1="128" y1="48" x2="101" y2="48" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M94,48 L102,44.5 L102,51.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="114" y="29.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#e8590c">$Q$</div></foreignObject>
  </g>
  <line x1="14" y1="2068" x2="30" y2="2068" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1964" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1974.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{kone ottaa lämmön, tekee työn}$</div></foreignObject>
  <line x1="40" y1="2004" x2="362" y2="2004" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="2010" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{hyötysuhde}$</div></foreignObject>
  <rect x="238" y="2008" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="2011" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = W/Q_1$</div></foreignObject>
  <rect x="40" y="2038" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,2042) scale(1.6)">
  <rect x="46" y="24" width="44" height="28" rx="4" fill="#ffffff" stroke="#1f2933" stroke-width="2.5"/>
  <path d="M62,4 L62,12 L59,12 L68,22 L77,12 L74,12 L74,4 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="94" y="5.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$Q_1$</div></foreignObject>
  <path d="M90,44 L118,44 L118,47 L128,38 L118,29 L118,32 L90,32 Z" fill="#2f9e44" stroke-linejoin="round"/>
  <foreignObject x="114" y="19.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$W$</div></foreignObject>
  <path d="M63,54 L63,64 L61,64 L68,72 L75,64 L73,64 L73,54 Z" fill="#d0d5da" stroke-linejoin="round"/>
  <foreignObject x="94" y="57.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$Q_2$</div></foreignObject>
  </g>
</svg>

Nyt voimme vastata alun kysymykseen näillä kahdella tarkistuksella. Lämpimässä autotallissa ($+20\,{}^\circ\text{C}$) mittari näytti ylipainetta $230\,\text{kPa}$. Kokonaispaine oli siis $101\,\text{kPa} + 230\,\text{kPa} = 331\,\text{kPa}$. Renkaan tilavuus pysyy melkein samana. Silloin kokonaispaine on verrannollinen kelvinlämpötilaan. Pakkasyön ($-20\,{}^\circ\text{C}$) jälkeen kokonaispaine on $$
\begin{aligned}
&331\,\text{kPa} \cdot 253\,\text{K} : 293\,\text{K} \\
&\approx 286\,\text{kPa}
\end{aligned}
$$. Mittari näyttää enää noin $185\,\text{kPa}$, vaikka ilmaa ei ole vuotanut.

<svg data-fig="rengas" viewBox="0 0 480 330" role="img" aria-label="Pylväskuvio mittakaavassa: renkaan ilman kokonaispaine kahdessa lämpötilassa. Kumpikin vaakapylväs on jaettu kahteen osaan: ilmanpaine 101 kPa ja ylipaine, jonka mittari näyttää. Lämpimässä autotallissa, +20 °C, ylipaine on 230 kPa ja kokonaispaine 331 kPa. Pakkasyön jälkeen, −20 °C, kokonaispaine on 286 kPa ja ylipaine 185 kPa. Kokonaispaine on pienentynyt samassa suhteessa kuin kelvinlämpötila. Mittarin lukema on kuitenkin pienentynyt 45 kPa eli noin viidenneksen." style="max-width:100%;font-size:20px">
  <line x1="140" y1="40" x2="140" y2="268" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="240" y1="40" x2="240" y2="268" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="340" y1="40" x2="340" y2="268" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="50" y="26" width="60" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px;color:#c92a2a">$+20\,{}^\circ\text{C}$</div></foreignObject>
  <rect x="40" y="60" width="101" height="46" fill="#f1dfb5" stroke="#1f2933" stroke-width="2"/>
  <rect x="141" y="60" width="230" height="46" fill="#f2a69c" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="76" y="71" width="29" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$p_0$</div></foreignObject>
  <foreignObject x="221" y="71" width="70" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$\Delta p = 230$</div></foreignObject>
  <foreignObject x="379" y="71" width="81" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px">$331\,\text{kPa}$</div></foreignObject>
  <foreignObject x="50" y="138" width="60" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px;color:#1971c2">$-20\,{}^\circ\text{C}$</div></foreignObject>
  <rect x="40" y="172" width="101" height="46" fill="#f1dfb5" stroke="#1f2933" stroke-width="2"/>
  <rect x="141" y="172" width="185" height="46" fill="#d0e6fb" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="76" y="183" width="29" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$p_0$</div></foreignObject>
  <foreignObject x="198.5" y="183" width="70" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$\Delta p = 185$</div></foreignObject>
  <foreignObject x="334" y="183" width="81" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px">$286\,\text{kPa}$</div></foreignObject>
  <line x1="39" y1="268" x2="392" y2="268" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M404,268 L391,274 L391,262 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="40" y1="269" x2="40" y2="40" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <line x1="140" y1="268" x2="140" y2="275" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="120.5" y="280" width="39" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#6b7480">$100$</div></foreignObject>
  <line x1="240" y1="268" x2="240" y2="275" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="220.5" y="280" width="39" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#6b7480">$200$</div></foreignObject>
  <line x1="340" y1="268" x2="340" y2="275" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="320.5" y="280" width="39" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#6b7480">$300$</div></foreignObject>
  <foreignObject x="16" y="280" width="18" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:20px;color:#6b7480">$0$</div></foreignObject>
  <foreignObject x="410" y="256" width="74" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px">$p\ (\text{kPa})$</div></foreignObject>
</svg>

```pysahdy
Miksi kaasun paineen laskussa ei käytetä suoraan mittarin lukemaa $230\,\text{kPa}$?
---
Mittari näyttää vain ylipaineen. Kaasun hiukkaset aiheuttavat koko paineen. Siksi ilmanpaine lisätään: $101\,\text{kPa} + 230\,\text{kPa} = 331\,\text{kPa}$.
```

## Kaava: Paine, kaasut ja lämpövoimakone

### Paine ja nesteen paine

```kaavat
voiman aiheuttama paine :: p = \frac{F}{A}
```

Tässä $p$ on paine ($\text{Pa}$), $F$ on pintaa vastaan kohtisuora voima ($\text{N}$) ja $A$ on pinta-ala ($\text{m}^2$). Kun neste on levossa, paine syvyydellä $h$ on

```kaavat
hydrostaattinen paine :: p = \rho g h
```

Tässä $\rho$ on nesteen tiheys ($\text{kg/m}^3$) ja $g = 9{,}81\,\text{m/s}^2$. Hydrostaattinen paine on ylipaine. Se riippuu vain syvyydestä ja tiheydestä. Kokonaispaine syvyydellä $h$ on $p_0 + \rho g h$. Tässä $p_0$ on paine nesteen pinnalla. Se on yleensä ilmanpaine, noin $101\,\text{kPa}$. Astian muoto ei vaikuta siihen. Paineen aiheuttama voima on aina kohtisuorassa pintaa vastaan.

### Kaasun tila

```kaavat
ideaalikaasun tilanyhtälö :: pV = nRT
```

Tässä $V$ on tilavuus ($\text{m}^3$), $n$ on ainemäärä ($\text{mol}$), $R = 8{,}31\,\tfrac{\text{J}}{\text{mol}\cdot\text{K}}$ ja $T$ on lämpötila kelvineinä. Ainemäärä saadaan massasta: $n = m/M$. Tässä $M$ on moolimassa. Yhtälö pätee eli on voimassa harvalle kaasulle. Kaasu on harvaa, kun paine ei ole kovin suuri eikä lämpötila kovin matala. Kun kaasun määrä pysyy samana,

```kaavat
tilanyhtälö vakioainemäärälle :: \frac{pV}{T} = \text{vakio}
```

Kahdessa eri tilassa siis $\tfrac{p_1 V_1}{T_1} = \tfrac{p_2 V_2}{T_2}$. Tästä saadaan kolme erikoistapausta. Kun lämpötila on vakio, pätee Boylen laki $p_1V_1 = p_2V_2$. Kun paine on vakio, $V \propto T$. Kun tilavuus on vakio, $p \propto T$. Merkki $\propto$ tarkoittaa, että suureet ovat suoraan verrannolliset. Kelvinlämpötila on

```latex
T = \theta + 273{,}15\,\text{K}
```

Tässä $\theta$ on celsiuslämpötilan lukuarvo. Kokeessa absoluuttinen nollapiste saadaan näin: $(\theta, p)$- tai $(\theta, V)$-suoraa jatketaan nollaan asti. Tulos on mallin ennuste. Todellinen kaasu tiivistyy eli muuttuu nesteeksi jo ennen sitä.

```pysahdy
Miksi suoran jatkaminen nollapaineeseen on vain kaasumallin ennuste?
---
Todellinen kaasu tiivistyy nesteeksi jo ennen sitä. Siksi suoran jatkaminen nollaan on vain kaasumallin ennuste.
```

### Kaasun työ ja lämpövoimakone

Kun kaasu laajenee vakiopaineessa, se tekee työn. Kun kaasua puristetaan, siihen tehdään työ:

```kaavat
kaasun tekemä laajenemistyö / kaasuun tehty puristustyö :: W = p\Delta V
```

Tässä $\Delta V$ on tilavuuden muutoksen suuruus ($\text{m}^3$). Työ on ($V$, $p$)-kuvaajan alle jäävä pinta-ala. Kaasun tekemää työtä merkitään $W_\text{k}$ ($\text{J}$). Vakiopaineessa laajeneva kaasu tekee työn $W_\text{k} = p\Delta V$. MAFY-taulukon kaavassa tätä työtä merkitään $W$. Termodynamiikan ensimmäinen pääsääntö kertoo, miten kaasun sisäenergia muuttuu:

```kaavat
lämpöopin 1. pääsääntö :: \Delta U = Q + W
```

Tässä $Q$ on lämpö, joka siirtyy kaasuun ($\text{J}$), ja $W$ on työ, joka tehdään kaasuun ($\text{J}$). Se on kaasun tekemän työn vastaluku: $W = -W_\text{k}$. Tehtävissä pääsääntö kirjoitetaan siksi muodossa $\Delta U = Q - W_\text{k}$. Kun kaasu laajenee, se tekee itse työn $W_\text{k} = p\Delta V$, ja sisäenergia pienenee tämän verran. Kun kaasua puristetaan, kaasuun tehty työ on $W = p\Delta V$ ja kaasun tekemä työ on negatiivinen.

Lämpövoimakone toimii kierroksina. Yhden kierroksen aikana kone ottaa kuumasta lähteestä lämmön $Q_1$ ($\text{J}$). Se tekee työn $W_\text{k}$ ($\text{J}$). Lisäksi se luovuttaa eli antaa lämmön $Q_2$ ($\text{J}$) kylmempään ympäristöön. Kierroksen lopussa koneen kaasu on samassa tilassa kuin alussa. Koneen hyötysuhde kertoo, kuinka suuri osa otetusta lämmöstä muuttuu työksi. Kaavassa MAFY merkitsee koneen tekemää työtä tunnuksella $W$. Se on koneen kaasun yhdessä kierroksessa tekemä työ $W_\text{k}$.

```kaavat
lämpövoimakoneen hyötysuhde :: \eta = \frac{W}{Q_1}
```

```pysahdy
Miksi lämpövoimakoneen hyötysuhde on aina alle $100\,\%$?
---
Koneen on luovutettava osa otetusta lämmöstä $Q_1$ kylmempään ympäristöön lämpönä $Q_2$. Siksi työ $W_\text{k}$ on pienempi kuin $Q_1$.
```

Osa lämmöstä on aina annettava kylmempään paikkaan. Siksi lämpövoimakoneen hyötysuhde jää selvästi alle $100\,\%$:n. Verrataan lämpötilaeroa $T_1 - T_2$ kuuman lähteen lämpötilaan $T_1$. Mitä pienempi ero on, sitä pienemmän osan lämmöstä kone voi muuttaa työksi. Voimalaitoksessa hyötysuhde lasketaan tehoista: sähköteho jaetaan polttoaineteholla.

<svg data-fig="kone" viewBox="0 0 420 470" role="img" aria-label="Lämpövoimakoneen energiavirrat yhden kierroksen aikana. Nuolten leveydet ovat mittakaavassa. Ylhäällä on kuuma lähde, jonka lämpötila on T1. Siitä tulee alas koneeseen leveä lämpönuoli Q1 = 1000 J. Koneesta lähtee oikealle kapea vihreä nuoli, työ W_k = 350 J. Koneesta lähtee myös alas lämpönuoli Q2 = 650 J kylmempään ympäristöön, jonka lämpötila on T2. Lähtevät nuolet ovat yhteensä yhtä leveät kuin tuleva nuoli." style="max-width:100%;font-size:20px">
  <image href="pics/fy9/fy9-kaasut-kone.webp" x="0" y="0" width="420" height="469" preserveAspectRatio="none"/>
  <foreignObject x="143.5" y="31" width="133" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$\text{kuuma lähde } T_1$</div></foreignObject>
  <foreignObject x="222" y="120" width="102" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px;color:#e8590c">$Q_1 = 1000\,\text{J}$</div></foreignObject>
  <foreignObject x="125" y="226" width="50" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$\text{kone}$</div></foreignObject>
  <foreignObject x="187" y="328" width="91" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px;color:#e8590c">$Q_2 = 650\,\text{J}$</div></foreignObject>
  <foreignObject x="230" y="188" width="91" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px;color:#2b8a3e">$W_\text{k} = 350\,\text{J}$</div></foreignObject>
  <foreignObject x="107" y="413" width="206" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$\text{kylmempi ympäristö } T_2$</div></foreignObject>
</svg>

```johda
Lämpövoimakone ottaa yhden kierroksen aikana kuumasta lähteestä lämmön $Q_1$. Se luovuttaa kylmempään ympäristöön lämmön $Q_2$. Johda työ $W_\text{k}$, jonka kone tekee yhden kierroksen aikana. Käytä lämpöjä $Q_1$ ja $Q_2$.
---
Käytetään lämpöopin 1. pääsääntöä muodossa $\Delta U = Q - W_\text{k}$. Sitä sovelletaan koneen kaasuun yhden kierroksen ajalta. Kierroksen lopussa kaasu on samassa tilassa kuin alussa. Siksi kaasun sisäenergia ei muutu: $\Delta U = 0$.

Kierroksen aikana kaasuun tulee lämpö $Q_1$. Kaasusta lähtee lämpö $Q_2$. Kaasuun siirtynyt lämpö on siis

$$Q = Q_1 - Q_2$$

Kone tekee itse työn $W_\text{k}$ ympäristöönsä. Siksi kaasuun tehty työ on $-W_\text{k}$. Samoin on laajenemisessa. Sijoitetaan tämä pääsääntöön:

$$0 = (Q_1 - Q_2) - W_\text{k}$$

Ratkaistaan koneen työ:

$$W_\text{k} = Q_1 - Q_2$$

Tulos tarkoittaa, että energia säilyy. Kuvassa tuleva lämpö $Q_1$ jakautuu kahteen osaan: työksi $W_\text{k}$ ja luovutetuksi lämmöksi $Q_2$.
```

## Yleisiä virheitä {Virheet}

- **Celsiusasteet suhteessa.** Kaasu lämpenee $20\,{}^\circ\text{C}$:sta $40\,{}^\circ\text{C}$:seen. Sen paine kasvaa vain noin $7\,\%$. Paine ei kaksinkertaistu: $313\,\text{K} : 293\,\text{K} \approx 1{,}07$.
- **Ylipaine kaasulakiin.** Mittarin lukema ei ole kaasun paine. Lisää ilmanpaine ennen laskua. Vähennä se vasta lopuksi, jos kysytään mittarin lukemaa.
- **Yksiköt sekaisin.** Tilanyhtälössä paine on pascaleina ja tilavuus kuutiometreinä. Kilopascalit ja litrat sopivat yhteen, koska $1\,\text{kPa} \cdot 1\,\textsf{l} = 1\,\text{J}$. Kilopascalit ja kuutiometrit antavat tuloksen, joka on tuhat kertaa väärä.
- **Paine ja voima sekaisin.** Sama voima pienelle alalle antaa suuren paineen. Paineesta saadaan voima vain niin, että paine kerrotaan alalla.
- **Imu vetää.** Imukuppi tai pilli ei vedä mitään. Ulkoilman paine työntää, kun paine sisällä on pienempi.
- **Lämpövoimakone voisi muuttaa kaiken lämmön työksi.** Kitkan poistaminen ei auta. Lämpöä $Q_2$ ei voi välttää.

## Kertaa tarvittaessa {Kertaa}

- Paine, ylipaine ja paine syvyydellä: [*Paine ja hydrostaattinen paine*](fy3-4.html).
- Boylen laki ja kaasujen tilanmuutokset: [*Kaasujen tilanmuutokset ja Boylen laki*](fy3-9.html). Ainemäärä ja tilanyhtälö: [*Ideaalikaasun tilanyhtälö*](fy3-10.html).
- Suoran jatkaminen nollaan ja sen epävarmuus: [*Absoluuttisen nollapisteen määrittäminen*](fy3-13.html).
- Kaasun työ, lämpövoimakone ja lämpöpumppu: [*Kaasun tekemä työ ja lämpövoimakone*](fy3-11.html). Voimalaitoksen hyötysuhde: [*Energiantuotanto ja voimalaitosten hyötysuhde*](fy3-15.html).
