# Paine, kaasut ja lämpövoimakone

> **Miksi** auton renkaiden paine pitää tarkistaa, kun pakkanen kiristyy, vaikka renkaista ei ole vuotanut ilmaa?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Kuvitus: pakkasaamu pihalla. Vasemmalla autotalli, jonka ovi on auki ja jonka sisällä palaa lämmin valo; seinällä roikkuu paineilmaletku. Pihalla seisoo auto, joka on ollut ulkona koko yön: sen katolla ja ikkunoissa on huurretta. Autotallin ulkoseinän lämpömittarin punainen pylväs on matalalla. Taustalla lumiset kuuset ja vaalea aamutaivas." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-kaasut-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Ydinajatus

Tämän tunnin tehtävät kiertyvät yhden suureen ympärille: **paine on pintaa vastaan kohtisuora voima jaettuna pinta-alalla**. Nesteessä paine syntyy yläpuolisen nesteen painosta, joten se kasvaa syvyyden mukana. Kaasussa se syntyy hiukkasten törmäyksistä astian seinämiin, joten se riippuu kaasun määrästä, tilavuudesta ja lämpötilasta. Kun kaasun paine työntää mäntää, kaasu tekee työtä, ja lämpövoimakone muuttaa näin osan lämmöstä työksi.

Tarkista kokeen kaasutehtävissä kaksi asiaa, ennen kuin sijoitat luvut. **Lämpötila kelvineinä**, koska kaasulait ovat verrannollisuuksia, jotka alkavat absoluuttisesta nollapisteestä. **Kokonaispaine**, koska painemittari näyttää yleensä vain ylipaineen, ja kaasun hiukkaset tuottavat koko paineen.

<svg data-fig="kartta" viewBox="0 0 344 750" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Aloita tilanteesta ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin alla on tilannekuva. Voima jakautuu pinta-alalle: paine on voima jaettuna pinta-alalla. Kuvassa levyä, jonka pinta-ala on A, painaa voima F alas. Syvyys nesteessä: nesteen paine on tiheys kertaa putoamiskiihtyvyys kertaa syvyys. Kuvassa on nestesäiliö, jonka nesteen tiheys on rho ja syvyys pinnasta h. Syvyys ja ilmanpaine: kokonaispaine on pinnan paine, yleensä ilmanpaine, plus nesteen paine. Kuvassa nesteen pintaa painaa ilmanpaine p nolla ja syvyys on h. Ainemäärä tiedossa: käytä tilanyhtälöä, paine kertaa tilavuus on ainemäärä kertaa kaasuvakio kertaa lämpötila. Kuvassa on astia, jossa on kaasua, ja kaasun suureet p, V, T ja n. Tila muuttuu, ainemäärä ei: kirjoita kaksi tilaa, paineen ja tilavuuden tulo jaettuna lämpötilalla on sama alussa ja lopussa. Kuvassa kaasu siirtyy tilasta yksi tilaan kaksi, ja kummallakin on p, V ja T. Lämpötila celsiusasteina: muunna kelvineiksi lisäämällä 273,15. Kuvassa on lämpömittari, jonka lukema theta on celsiusasteina ja josta saadaan lämpötila T kelvineinä. Paine vakio, tilavuus muuttuu: työn suuruus on paine kertaa tilavuuden muutoksen suuruus. Kuvassa kaasun mäntä siirtyy ja tilavuus muuttuu määrän delta V vakiopaineessa p. Sisäenergia muuttuu: lämpöopin ensimmäinen pääsääntö, sisäenergian muutos on lämpö plus työ. Kuvassa kaasuun tuodaan lämpöä Q ja mäntä tekee siihen työtä W. Kone ottaa lämmön ja tekee työn: lämpövoimakoneen hyötysuhde on työ jaettuna otetulla lämmöllä. Kuvassa kone ottaa lämmön Q yksi, tekee työn W ja luovuttaa lämmön Q kaksi." class="fig-rows1" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="336" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="4" y="27" width="336" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{tilanne ensin, sitten tunnusmerkki}$</div></foreignObject>
  <path d="M4,51.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,56)">
  <path d="M8,52 H56" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="18" y="40" width="28" height="12" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M32,8 L32,39" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M34.6,34.2 L32,39 L29.4,34.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="30" y="12" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <foreignObject x="46.5" y="38" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  </g>
  <foreignObject x="78" y="64" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{voima jakautuu pinta-alalle}$</div></foreignObject>
  <foreignObject x="78" y="89" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{paine}$</div></foreignObject>
  <rect x="162" y="87" width="96" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="166" y="90" width="88" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p = F/A$</div></foreignObject>
  <path d="M4,123.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,128)">
  <rect x="13" y="28" width="38.5" height="25" fill="#dfe6d5"/>
  <path d="M13,28 H51" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M12,22 V54 H52 V22" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M24,28 V46 M21,28 h6 M21,46 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="36" cy="46" r="2.2" fill="#1a4b2e"/>
  <foreignObject x="24.5" y="30" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$h$</div></foreignObject>
  <foreignObject x="37.5" y="30" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\rho$</div></foreignObject>
  </g>
  <foreignObject x="78" y="136" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{syvyys nesteessä}$</div></foreignObject>
  <foreignObject x="78" y="161" width="143" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{nesteen paine}$</div></foreignObject>
  <rect x="229" y="159" width="96" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="233" y="162" width="88" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p = \rho g h$</div></foreignObject>
  <path d="M4,195.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,206)">
  <rect x="13" y="28" width="38.5" height="25" fill="#dfe6d5"/>
  <path d="M13,28 H51" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M12,22 V54 H52 V22" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M24,28 V46 M21,28 h6 M21,46 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="36" cy="46" r="2.2" fill="#1a4b2e"/>
  <foreignObject x="24.5" y="30" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$h$</div></foreignObject>
  <path d="M38,5 L38,25" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M40.6,20.2 L38,25 L35.4,20.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="37" y="5" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$p_0$</div></foreignObject>
  </g>
  <foreignObject x="78" y="200" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{syvyys ja ilmanpaine}$</div></foreignObject>
  <foreignObject x="78" y="225" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kokonaispaine}$</div></foreignObject>
  <rect x="78" y="250" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="253" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p = p_0 + \rho g h$</div></foreignObject>
  <path d="M4,279.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,284)">
  <rect x="12" y="14" width="40" height="38" rx="3" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="20" cy="24" r="1.8" fill="#7d9a86"/>
  <circle cx="30" cy="20" r="1.8" fill="#7d9a86"/>
  <circle cx="42" cy="26" r="1.8" fill="#7d9a86"/>
  <circle cx="24" cy="38" r="1.8" fill="#7d9a86"/>
  <circle cx="37" cy="36" r="1.8" fill="#7d9a86"/>
  <circle cx="46" cy="43" r="1.8" fill="#7d9a86"/>
  <circle cx="20" cy="46" r="1.8" fill="#7d9a86"/>
  <circle cx="32" cy="46" r="1.8" fill="#7d9a86"/>
  <foreignObject x="23.5" y="23" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$n$</div></foreignObject>
  <foreignObject x="-0.5" y="2" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$p$</div></foreignObject>
  <foreignObject x="51.5" y="2" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$V$</div></foreignObject>
  <foreignObject x="51.5" y="50" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$T$</div></foreignObject>
  </g>
  <foreignObject x="78" y="292" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{ainemäärä (mol) tiedossa}$</div></foreignObject>
  <foreignObject x="78" y="317" width="134" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{tilanyhtälö}$</div></foreignObject>
  <rect x="220" y="315" width="110" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="224" y="318" width="102" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$pV = nRT$</div></foreignObject>
  <path d="M4,351.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,362)">
  <rect x="4" y="22" width="18" height="22" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="40" y="16" width="20" height="30" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="9" cy="28" r="1.8" fill="#7d9a86"/>
  <circle cx="16" cy="33" r="1.8" fill="#7d9a86"/>
  <circle cx="10" cy="39" r="1.8" fill="#7d9a86"/>
  <circle cx="46" cy="22" r="1.8" fill="#7d9a86"/>
  <circle cx="54" cy="28" r="1.8" fill="#7d9a86"/>
  <circle cx="46" cy="34" r="1.8" fill="#7d9a86"/>
  <circle cx="54" cy="40" r="1.8" fill="#7d9a86"/>
  <path d="M26,33 L36,33" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M31.2,30.4 L36,33 L31.2,35.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="1" y="2.5" width="40" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:10.5px;color:#1a4b2e">$p_1V_1T_1$</div></foreignObject>
  <foreignObject x="23" y="49.5" width="40" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:10.5px;color:#1a4b2e">$p_2V_2T_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="356" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{tila muuttuu, ainemäärä ei}$</div></foreignObject>
  <foreignObject x="78" y="381" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kaksi tilaa}$</div></foreignObject>
  <rect x="78" y="406" width="176" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="409" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p_1V_1/T_1 = p_2V_2/T_2$</div></foreignObject>
  <path d="M4,435.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,446)">
  <path d="M20,10 a4,4 0 0 1 8,0 V40 a8,8 0 1 1 -8,0 Z" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M24,24 V46" fill="none" stroke="#d76a10" stroke-width="3" stroke-linecap="round"/>
  <circle cx="24" cy="47" r="5" fill="#d76a10"/>
  <path d="M30,16 h4 M30,24 h4 M30,32 h4" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33.5" y="16" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\theta$</div></foreignObject>
  <path d="M38,42 L50,42" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round"/>
  <path d="M45.2,39.4 L50,42 L45.2,44.6" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50.5" y="35" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$T$</div></foreignObject>
  </g>
  <foreignObject x="78" y="440" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{lämpötila celsiusasteina}$</div></foreignObject>
  <foreignObject x="78" y="465" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{muunna kelvineiksi}$</div></foreignObject>
  <rect x="78" y="490" width="170" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="493" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$T = \theta + 273{,}15\,\text{K}$</div></foreignObject>
  <path d="M4,519.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,524)">
  <rect x="16" y="30" width="32" height="26" fill="#dfe6d5"/>
  <path d="M16,10 V56 H48 V10" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="16" y="25" width="32" height="5" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M16,18 H48" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="22" cy="38" r="1.8" fill="#7d9a86"/>
  <circle cx="34" cy="36" r="1.8" fill="#7d9a86"/>
  <circle cx="42" cy="44" r="1.8" fill="#7d9a86"/>
  <circle cx="26" cy="48" r="1.8" fill="#7d9a86"/>
  <circle cx="38" cy="50" r="1.8" fill="#7d9a86"/>
  <path d="M32,2 L32,22" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M34.6,17.2 L32,22 L29.4,17.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33.5" y="1" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$p$</div></foreignObject>
  <path d="M53,18 V25 M50,18 h6 M50,25 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="29.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta V$</div></foreignObject>
  </g>
  <foreignObject x="78" y="532" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{paine vakio, tilavuus muuttuu}$</div></foreignObject>
  <foreignObject x="78" y="557" width="134" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{työn suuruus}$</div></foreignObject>
  <rect x="220" y="555" width="108" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="224" y="558" width="100" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$W = p\Delta V$</div></foreignObject>
  <path d="M4,591.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,602)">
  <rect x="16" y="28" width="32" height="28" fill="#dfe6d5"/>
  <path d="M16,10 V56 H48 V10" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="16" y="23" width="32" height="5" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="22" cy="36" r="1.8" fill="#7d9a86"/>
  <circle cx="34" cy="34" r="1.8" fill="#7d9a86"/>
  <circle cx="42" cy="42" r="1.8" fill="#7d9a86"/>
  <circle cx="26" cy="47" r="1.8" fill="#7d9a86"/>
  <circle cx="38" cy="50" r="1.8" fill="#7d9a86"/>
  <path d="M32,3 L32,20" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round"/>
  <path d="M34.6,15.2 L32,20 L29.4,15.2" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="35.5" y="2" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$W$</div></foreignObject>
  <path d="M63,44 L51,44" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M55.8,46.6 L51,44 L55.8,41.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50.5" y="28" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q$</div></foreignObject>
  </g>
  <foreignObject x="78" y="596" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{sisäenergia muuttuu}$</div></foreignObject>
  <foreignObject x="78" y="621" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{1. pääsääntö}$</div></foreignObject>
  <rect x="78" y="646" width="128" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="649" width="120" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Delta U = Q + W$</div></foreignObject>
  <path d="M4,675.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,680)">
  <rect x="18" y="22" width="24" height="20" rx="3" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M30,3 L30,19" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M32.6,14.2 L30,19 L27.4,14.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="30" y="2" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q_1$</div></foreignObject>
  <path d="M44,32 L60,32" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round"/>
  <path d="M55.2,29.4 L60,32 L55.2,34.6" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46.5" y="15" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$W$</div></foreignObject>
  <path d="M30,45 L30,60" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M32.6,55.2 L30,60 L27.4,55.2" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="30" y="48" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="688" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kone ottaa lämmön, tekee työn}$</div></foreignObject>
  <foreignObject x="78" y="713" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{hyötysuhde}$</div></foreignObject>
  <rect x="210" y="711" width="106" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="214" y="714" width="98" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = W/Q_1$</div></foreignObject>
  <path d="M4,747.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-2" viewBox="0 0 702 428" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Aloita tilanteesta ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin alla on tilannekuva. Voima jakautuu pinta-alalle: paine on voima jaettuna pinta-alalla. Kuvassa levyä, jonka pinta-ala on A, painaa voima F alas. Syvyys nesteessä: nesteen paine on tiheys kertaa putoamiskiihtyvyys kertaa syvyys. Kuvassa on nestesäiliö, jonka nesteen tiheys on rho ja syvyys pinnasta h. Syvyys ja ilmanpaine: kokonaispaine on pinnan paine, yleensä ilmanpaine, plus nesteen paine. Kuvassa nesteen pintaa painaa ilmanpaine p nolla ja syvyys on h. Ainemäärä tiedossa: käytä tilanyhtälöä, paine kertaa tilavuus on ainemäärä kertaa kaasuvakio kertaa lämpötila. Kuvassa on astia, jossa on kaasua, ja kaasun suureet p, V, T ja n. Tila muuttuu, ainemäärä ei: kirjoita kaksi tilaa, paineen ja tilavuuden tulo jaettuna lämpötilalla on sama alussa ja lopussa. Kuvassa kaasu siirtyy tilasta yksi tilaan kaksi, ja kummallakin on p, V ja T. Lämpötila celsiusasteina: muunna kelvineiksi lisäämällä 273,15. Kuvassa on lämpömittari, jonka lukema theta on celsiusasteina ja josta saadaan lämpötila T kelvineinä. Paine vakio, tilavuus muuttuu: työn suuruus on paine kertaa tilavuuden muutoksen suuruus. Kuvassa kaasun mäntä siirtyy ja tilavuus muuttuu määrän delta V vakiopaineessa p. Sisäenergia muuttuu: lämpöopin ensimmäinen pääsääntö, sisäenergian muutos on lämpö plus työ. Kuvassa kaasuun tuodaan lämpöä Q ja mäntä tekee siihen työtä W. Kone ottaa lämmön ja tekee työn: lämpövoimakoneen hyötysuhde on työ jaettuna otetulla lämmöllä. Kuvassa kone ottaa lämmön Q yksi, tekee työn W ja luovuttaa lämmön Q kaksi." class="fig-rows2" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="223" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="233" y="4" width="465" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{tilanne ensin, sitten tunnusmerkki}$</div></foreignObject>
  <path d="M4,29.5 h694" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,34)">
  <path d="M8,52 H56" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="18" y="40" width="28" height="12" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M32,8 L32,39" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M34.6,34.2 L32,39 L29.4,34.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="30" y="12" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <foreignObject x="46.5" y="38" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  </g>
  <foreignObject x="78" y="42" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{voima jakautuu pinta-alalle}$</div></foreignObject>
  <foreignObject x="78" y="67" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{paine}$</div></foreignObject>
  <rect x="162" y="65" width="96" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="166" y="68" width="88" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p = F/A$</div></foreignObject>
  <path d="M4,101.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,34)">
  <rect x="13" y="28" width="38.5" height="25" fill="#dfe6d5"/>
  <path d="M13,28 H51" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M12,22 V54 H52 V22" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M24,28 V46 M21,28 h6 M21,46 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="36" cy="46" r="2.2" fill="#1a4b2e"/>
  <foreignObject x="24.5" y="30" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$h$</div></foreignObject>
  <foreignObject x="37.5" y="30" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\rho$</div></foreignObject>
  </g>
  <foreignObject x="436" y="42" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{syvyys nesteessä}$</div></foreignObject>
  <foreignObject x="436" y="67" width="143" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{nesteen paine}$</div></foreignObject>
  <rect x="587" y="65" width="96" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="591" y="68" width="88" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p = \rho g h$</div></foreignObject>
  <path d="M362,101.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,112)">
  <rect x="13" y="28" width="38.5" height="25" fill="#dfe6d5"/>
  <path d="M13,28 H51" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M12,22 V54 H52 V22" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M24,28 V46 M21,28 h6 M21,46 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="36" cy="46" r="2.2" fill="#1a4b2e"/>
  <foreignObject x="24.5" y="30" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$h$</div></foreignObject>
  <path d="M38,5 L38,25" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M40.6,20.2 L38,25 L35.4,20.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="37" y="5" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$p_0$</div></foreignObject>
  </g>
  <foreignObject x="78" y="106" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{syvyys ja ilmanpaine}$</div></foreignObject>
  <foreignObject x="78" y="131" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kokonaispaine}$</div></foreignObject>
  <rect x="78" y="156" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="159" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p = p_0 + \rho g h$</div></foreignObject>
  <path d="M4,185.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,112)">
  <rect x="12" y="14" width="40" height="38" rx="3" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="20" cy="24" r="1.8" fill="#7d9a86"/>
  <circle cx="30" cy="20" r="1.8" fill="#7d9a86"/>
  <circle cx="42" cy="26" r="1.8" fill="#7d9a86"/>
  <circle cx="24" cy="38" r="1.8" fill="#7d9a86"/>
  <circle cx="37" cy="36" r="1.8" fill="#7d9a86"/>
  <circle cx="46" cy="43" r="1.8" fill="#7d9a86"/>
  <circle cx="20" cy="46" r="1.8" fill="#7d9a86"/>
  <circle cx="32" cy="46" r="1.8" fill="#7d9a86"/>
  <foreignObject x="23.5" y="23" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$n$</div></foreignObject>
  <foreignObject x="-0.5" y="2" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$p$</div></foreignObject>
  <foreignObject x="51.5" y="2" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$V$</div></foreignObject>
  <foreignObject x="51.5" y="50" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$T$</div></foreignObject>
  </g>
  <foreignObject x="436" y="120" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{ainemäärä (mol) tiedossa}$</div></foreignObject>
  <foreignObject x="436" y="145" width="134" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{tilanyhtälö}$</div></foreignObject>
  <rect x="578" y="143" width="110" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="582" y="146" width="102" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$pV = nRT$</div></foreignObject>
  <path d="M362,185.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,196)">
  <rect x="4" y="22" width="18" height="22" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="40" y="16" width="20" height="30" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="9" cy="28" r="1.8" fill="#7d9a86"/>
  <circle cx="16" cy="33" r="1.8" fill="#7d9a86"/>
  <circle cx="10" cy="39" r="1.8" fill="#7d9a86"/>
  <circle cx="46" cy="22" r="1.8" fill="#7d9a86"/>
  <circle cx="54" cy="28" r="1.8" fill="#7d9a86"/>
  <circle cx="46" cy="34" r="1.8" fill="#7d9a86"/>
  <circle cx="54" cy="40" r="1.8" fill="#7d9a86"/>
  <path d="M26,33 L36,33" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M31.2,30.4 L36,33 L31.2,35.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="1" y="2.5" width="40" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:10.5px;color:#1a4b2e">$p_1V_1T_1$</div></foreignObject>
  <foreignObject x="23" y="49.5" width="40" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:10.5px;color:#1a4b2e">$p_2V_2T_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="190" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{tila muuttuu, ainemäärä ei}$</div></foreignObject>
  <foreignObject x="78" y="215" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kaksi tilaa}$</div></foreignObject>
  <rect x="78" y="240" width="176" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="243" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p_1V_1/T_1 = p_2V_2/T_2$</div></foreignObject>
  <path d="M4,269.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,196)">
  <path d="M20,10 a4,4 0 0 1 8,0 V40 a8,8 0 1 1 -8,0 Z" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M24,24 V46" fill="none" stroke="#d76a10" stroke-width="3" stroke-linecap="round"/>
  <circle cx="24" cy="47" r="5" fill="#d76a10"/>
  <path d="M30,16 h4 M30,24 h4 M30,32 h4" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33.5" y="16" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\theta$</div></foreignObject>
  <path d="M38,42 L50,42" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round"/>
  <path d="M45.2,39.4 L50,42 L45.2,44.6" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50.5" y="35" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$T$</div></foreignObject>
  </g>
  <foreignObject x="436" y="190" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{lämpötila celsiusasteina}$</div></foreignObject>
  <foreignObject x="436" y="215" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{muunna kelvineiksi}$</div></foreignObject>
  <rect x="436" y="240" width="170" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="243" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$T = \theta + 273{,}15\,\text{K}$</div></foreignObject>
  <path d="M362,269.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,280)">
  <rect x="16" y="30" width="32" height="26" fill="#dfe6d5"/>
  <path d="M16,10 V56 H48 V10" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="16" y="25" width="32" height="5" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M16,18 H48" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="22" cy="38" r="1.8" fill="#7d9a86"/>
  <circle cx="34" cy="36" r="1.8" fill="#7d9a86"/>
  <circle cx="42" cy="44" r="1.8" fill="#7d9a86"/>
  <circle cx="26" cy="48" r="1.8" fill="#7d9a86"/>
  <circle cx="38" cy="50" r="1.8" fill="#7d9a86"/>
  <path d="M32,2 L32,22" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M34.6,17.2 L32,22 L29.4,17.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33.5" y="1" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$p$</div></foreignObject>
  <path d="M53,18 V25 M50,18 h6 M50,25 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="29.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta V$</div></foreignObject>
  </g>
  <foreignObject x="78" y="288" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{paine vakio, tilavuus muuttuu}$</div></foreignObject>
  <foreignObject x="78" y="313" width="134" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{työn suuruus}$</div></foreignObject>
  <rect x="220" y="311" width="108" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="224" y="314" width="100" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$W = p\Delta V$</div></foreignObject>
  <path d="M4,353.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,280)">
  <rect x="16" y="28" width="32" height="28" fill="#dfe6d5"/>
  <path d="M16,10 V56 H48 V10" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="16" y="23" width="32" height="5" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="22" cy="36" r="1.8" fill="#7d9a86"/>
  <circle cx="34" cy="34" r="1.8" fill="#7d9a86"/>
  <circle cx="42" cy="42" r="1.8" fill="#7d9a86"/>
  <circle cx="26" cy="47" r="1.8" fill="#7d9a86"/>
  <circle cx="38" cy="50" r="1.8" fill="#7d9a86"/>
  <path d="M32,3 L32,20" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round"/>
  <path d="M34.6,15.2 L32,20 L29.4,15.2" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="35.5" y="2" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$W$</div></foreignObject>
  <path d="M63,44 L51,44" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M55.8,46.6 L51,44 L55.8,41.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50.5" y="28" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q$</div></foreignObject>
  </g>
  <foreignObject x="436" y="274" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{sisäenergia muuttuu}$</div></foreignObject>
  <foreignObject x="436" y="299" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{1. pääsääntö}$</div></foreignObject>
  <rect x="436" y="324" width="128" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="327" width="120" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Delta U = Q + W$</div></foreignObject>
  <path d="M362,353.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,358)">
  <rect x="18" y="22" width="24" height="20" rx="3" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M30,3 L30,19" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M32.6,14.2 L30,19 L27.4,14.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="30" y="2" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q_1$</div></foreignObject>
  <path d="M44,32 L60,32" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round"/>
  <path d="M55.2,29.4 L60,32 L55.2,34.6" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46.5" y="15" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$W$</div></foreignObject>
  <path d="M30,45 L30,60" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M32.6,55.2 L30,60 L27.4,55.2" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="30" y="48" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="366" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kone ottaa lämmön, tekee työn}$</div></foreignObject>
  <foreignObject x="78" y="391" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{hyötysuhde}$</div></foreignObject>
  <rect x="210" y="389" width="106" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="214" y="392" width="98" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = W/Q_1$</div></foreignObject>
  <path d="M4,425.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-3" viewBox="0 0 1060 284" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Aloita tilanteesta ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin alla on tilannekuva. Voima jakautuu pinta-alalle: paine on voima jaettuna pinta-alalla. Kuvassa levyä, jonka pinta-ala on A, painaa voima F alas. Syvyys nesteessä: nesteen paine on tiheys kertaa putoamiskiihtyvyys kertaa syvyys. Kuvassa on nestesäiliö, jonka nesteen tiheys on rho ja syvyys pinnasta h. Syvyys ja ilmanpaine: kokonaispaine on pinnan paine, yleensä ilmanpaine, plus nesteen paine. Kuvassa nesteen pintaa painaa ilmanpaine p nolla ja syvyys on h. Ainemäärä tiedossa: käytä tilanyhtälöä, paine kertaa tilavuus on ainemäärä kertaa kaasuvakio kertaa lämpötila. Kuvassa on astia, jossa on kaasua, ja kaasun suureet p, V, T ja n. Tila muuttuu, ainemäärä ei: kirjoita kaksi tilaa, paineen ja tilavuuden tulo jaettuna lämpötilalla on sama alussa ja lopussa. Kuvassa kaasu siirtyy tilasta yksi tilaan kaksi, ja kummallakin on p, V ja T. Lämpötila celsiusasteina: muunna kelvineiksi lisäämällä 273,15. Kuvassa on lämpömittari, jonka lukema theta on celsiusasteina ja josta saadaan lämpötila T kelvineinä. Paine vakio, tilavuus muuttuu: työn suuruus on paine kertaa tilavuuden muutoksen suuruus. Kuvassa kaasun mäntä siirtyy ja tilavuus muuttuu määrän delta V vakiopaineessa p. Sisäenergia muuttuu: lämpöopin ensimmäinen pääsääntö, sisäenergian muutos on lämpö plus työ. Kuvassa kaasuun tuodaan lämpöä Q ja mäntä tekee siihen työtä W. Kone ottaa lämmön ja tekee työn: lämpövoimakoneen hyötysuhde on työ jaettuna otetulla lämmöllä. Kuvassa kone ottaa lämmön Q yksi, tekee työn W ja luovuttaa lämmön Q kaksi." class="fig-rows3" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="223" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="233" y="4" width="823" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{tilanne ensin, sitten tunnusmerkki}$</div></foreignObject>
  <path d="M4,29.5 h1052" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,40)">
  <path d="M8,52 H56" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="18" y="40" width="28" height="12" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M32,8 L32,39" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M34.6,34.2 L32,39 L29.4,34.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="30" y="12" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <foreignObject x="46.5" y="38" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  </g>
  <foreignObject x="78" y="48" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{voima jakautuu pinta-alalle}$</div></foreignObject>
  <foreignObject x="78" y="73" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{paine}$</div></foreignObject>
  <rect x="162" y="71" width="96" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="166" y="74" width="88" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p = F/A$</div></foreignObject>
  <path d="M4,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,40)">
  <rect x="13" y="28" width="38.5" height="25" fill="#dfe6d5"/>
  <path d="M13,28 H51" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M12,22 V54 H52 V22" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M24,28 V46 M21,28 h6 M21,46 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="36" cy="46" r="2.2" fill="#1a4b2e"/>
  <foreignObject x="24.5" y="30" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$h$</div></foreignObject>
  <foreignObject x="37.5" y="30" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\rho$</div></foreignObject>
  </g>
  <foreignObject x="436" y="48" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{syvyys nesteessä}$</div></foreignObject>
  <foreignObject x="436" y="73" width="143" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{nesteen paine}$</div></foreignObject>
  <rect x="587" y="71" width="96" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="591" y="74" width="88" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p = \rho g h$</div></foreignObject>
  <path d="M362,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,40)">
  <rect x="13" y="28" width="38.5" height="25" fill="#dfe6d5"/>
  <path d="M13,28 H51" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M12,22 V54 H52 V22" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M24,28 V46 M21,28 h6 M21,46 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="36" cy="46" r="2.2" fill="#1a4b2e"/>
  <foreignObject x="24.5" y="30" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$h$</div></foreignObject>
  <path d="M38,5 L38,25" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M40.6,20.2 L38,25 L35.4,20.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="37" y="5" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$p_0$</div></foreignObject>
  </g>
  <foreignObject x="794" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{syvyys ja ilmanpaine}$</div></foreignObject>
  <foreignObject x="794" y="59" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kokonaispaine}$</div></foreignObject>
  <rect x="794" y="84" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="87" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p = p_0 + \rho g h$</div></foreignObject>
  <path d="M720,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,124)">
  <rect x="12" y="14" width="40" height="38" rx="3" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="20" cy="24" r="1.8" fill="#7d9a86"/>
  <circle cx="30" cy="20" r="1.8" fill="#7d9a86"/>
  <circle cx="42" cy="26" r="1.8" fill="#7d9a86"/>
  <circle cx="24" cy="38" r="1.8" fill="#7d9a86"/>
  <circle cx="37" cy="36" r="1.8" fill="#7d9a86"/>
  <circle cx="46" cy="43" r="1.8" fill="#7d9a86"/>
  <circle cx="20" cy="46" r="1.8" fill="#7d9a86"/>
  <circle cx="32" cy="46" r="1.8" fill="#7d9a86"/>
  <foreignObject x="23.5" y="23" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$n$</div></foreignObject>
  <foreignObject x="-0.5" y="2" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$p$</div></foreignObject>
  <foreignObject x="51.5" y="2" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$V$</div></foreignObject>
  <foreignObject x="51.5" y="50" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$T$</div></foreignObject>
  </g>
  <foreignObject x="78" y="132" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{ainemäärä (mol) tiedossa}$</div></foreignObject>
  <foreignObject x="78" y="157" width="134" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{tilanyhtälö}$</div></foreignObject>
  <rect x="220" y="155" width="110" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="224" y="158" width="102" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$pV = nRT$</div></foreignObject>
  <path d="M4,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,124)">
  <rect x="4" y="22" width="18" height="22" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="40" y="16" width="20" height="30" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="9" cy="28" r="1.8" fill="#7d9a86"/>
  <circle cx="16" cy="33" r="1.8" fill="#7d9a86"/>
  <circle cx="10" cy="39" r="1.8" fill="#7d9a86"/>
  <circle cx="46" cy="22" r="1.8" fill="#7d9a86"/>
  <circle cx="54" cy="28" r="1.8" fill="#7d9a86"/>
  <circle cx="46" cy="34" r="1.8" fill="#7d9a86"/>
  <circle cx="54" cy="40" r="1.8" fill="#7d9a86"/>
  <path d="M26,33 L36,33" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M31.2,30.4 L36,33 L31.2,35.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="1" y="2.5" width="40" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:10.5px;color:#1a4b2e">$p_1V_1T_1$</div></foreignObject>
  <foreignObject x="23" y="49.5" width="40" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:10.5px;color:#1a4b2e">$p_2V_2T_2$</div></foreignObject>
  </g>
  <foreignObject x="436" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{tila muuttuu, ainemäärä ei}$</div></foreignObject>
  <foreignObject x="436" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kaksi tilaa}$</div></foreignObject>
  <rect x="436" y="168" width="176" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="171" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p_1V_1/T_1 = p_2V_2/T_2$</div></foreignObject>
  <path d="M362,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,124)">
  <path d="M20,10 a4,4 0 0 1 8,0 V40 a8,8 0 1 1 -8,0 Z" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M24,24 V46" fill="none" stroke="#d76a10" stroke-width="3" stroke-linecap="round"/>
  <circle cx="24" cy="47" r="5" fill="#d76a10"/>
  <path d="M30,16 h4 M30,24 h4 M30,32 h4" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33.5" y="16" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\theta$</div></foreignObject>
  <path d="M38,42 L50,42" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round"/>
  <path d="M45.2,39.4 L50,42 L45.2,44.6" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50.5" y="35" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$T$</div></foreignObject>
  </g>
  <foreignObject x="794" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{lämpötila celsiusasteina}$</div></foreignObject>
  <foreignObject x="794" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{muunna kelvineiksi}$</div></foreignObject>
  <rect x="794" y="168" width="170" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="171" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$T = \theta + 273{,}15\,\text{K}$</div></foreignObject>
  <path d="M720,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,208)">
  <rect x="16" y="30" width="32" height="26" fill="#dfe6d5"/>
  <path d="M16,10 V56 H48 V10" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="16" y="25" width="32" height="5" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M16,18 H48" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="22" cy="38" r="1.8" fill="#7d9a86"/>
  <circle cx="34" cy="36" r="1.8" fill="#7d9a86"/>
  <circle cx="42" cy="44" r="1.8" fill="#7d9a86"/>
  <circle cx="26" cy="48" r="1.8" fill="#7d9a86"/>
  <circle cx="38" cy="50" r="1.8" fill="#7d9a86"/>
  <path d="M32,2 L32,22" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M34.6,17.2 L32,22 L29.4,17.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33.5" y="1" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$p$</div></foreignObject>
  <path d="M53,18 V25 M50,18 h6 M50,25 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="29.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta V$</div></foreignObject>
  </g>
  <foreignObject x="78" y="216" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{paine vakio, tilavuus muuttuu}$</div></foreignObject>
  <foreignObject x="78" y="241" width="134" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{työn suuruus}$</div></foreignObject>
  <rect x="220" y="239" width="108" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="224" y="242" width="100" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$W = p\Delta V$</div></foreignObject>
  <path d="M4,281.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,208)">
  <rect x="16" y="28" width="32" height="28" fill="#dfe6d5"/>
  <path d="M16,10 V56 H48 V10" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="16" y="23" width="32" height="5" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="22" cy="36" r="1.8" fill="#7d9a86"/>
  <circle cx="34" cy="34" r="1.8" fill="#7d9a86"/>
  <circle cx="42" cy="42" r="1.8" fill="#7d9a86"/>
  <circle cx="26" cy="47" r="1.8" fill="#7d9a86"/>
  <circle cx="38" cy="50" r="1.8" fill="#7d9a86"/>
  <path d="M32,3 L32,20" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round"/>
  <path d="M34.6,15.2 L32,20 L29.4,15.2" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="35.5" y="2" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$W$</div></foreignObject>
  <path d="M63,44 L51,44" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M55.8,46.6 L51,44 L55.8,41.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50.5" y="28" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q$</div></foreignObject>
  </g>
  <foreignObject x="436" y="202" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{sisäenergia muuttuu}$</div></foreignObject>
  <foreignObject x="436" y="227" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{1. pääsääntö}$</div></foreignObject>
  <rect x="436" y="252" width="128" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="255" width="120" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Delta U = Q + W$</div></foreignObject>
  <path d="M362,281.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,208)">
  <rect x="18" y="22" width="24" height="20" rx="3" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M30,3 L30,19" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M32.6,14.2 L30,19 L27.4,14.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="30" y="2" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q_1$</div></foreignObject>
  <path d="M44,32 L60,32" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round"/>
  <path d="M55.2,29.4 L60,32 L55.2,34.6" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46.5" y="15" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$W$</div></foreignObject>
  <path d="M30,45 L30,60" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M32.6,55.2 L30,60 L27.4,55.2" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="30" y="48" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q_2$</div></foreignObject>
  </g>
  <foreignObject x="794" y="216" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kone ottaa lämmön, tekee työn}$</div></foreignObject>
  <foreignObject x="794" y="241" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{hyötysuhde}$</div></foreignObject>
  <rect x="926" y="239" width="106" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="930" y="242" width="98" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = W/Q_1$</div></foreignObject>
  <path d="M720,281.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>

Alun kysymys ratkeaa näillä kahdella tarkistuksella. Lämpimässä autotallissa ($+20\,{}^\circ\text{C}$) mittari näytti ylipainetta $230\,\text{kPa}$, joten kokonaispaine oli $101\,\text{kPa} + 230\,\text{kPa} = 331\,\text{kPa}$. Kun renkaan tilavuus pysyy lähes samana, kokonaispaine on verrannollinen kelvinlämpötilaan: pakkasyön ($-20\,{}^\circ\text{C}$) jälkeen se on $$
\begin{aligned}
&331\,\text{kPa} \cdot 253\,\text{K} : 293\,\text{K} \\
&\approx 286\,\text{kPa}
\end{aligned}
$$. Mittari näyttää enää noin $185\,\text{kPa}$, vaikka ilmaa ei ole vuotanut.

<svg data-fig="rengas" viewBox="0 0 480 330" role="img" aria-label="Pylväskuvio mittakaavassa: renkaan ilman kokonaispaine kahdessa lämpötilassa. Kumpikin vaakapylväs on jaettu kahteen osaan: ilmanpaine 101 kPa ja mittarin näyttämä ylipaine. Lämpimässä autotallissa, +20 °C, ylipaine on 230 kPa ja kokonaispaine 331 kPa. Pakkasyön jälkeen, −20 °C, kokonaispaine on 286 kPa ja ylipaine 185 kPa. Kokonaispaine on pienentynyt kelvinlämpötilan suhteessa, mutta mittarin lukema on pienentynyt 45 kPa eli noin viidenneksen." style="max-width:100%;font-size:20px">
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
Mittari näyttää vain ylipaineen, mutta kaasun hiukkaset tuottavat koko paineen. Siksi lisätään ilmanpaine: $101\,\text{kPa} + 230\,\text{kPa} = 331\,\text{kPa}$.
```

## Kaava: Paine, kaasut ja lämpövoimakone

### Paine ja nesteen paine

```kaavat
voiman aiheuttama paine :: p = \frac{F}{A}
```

missä $p$ on paine ($\text{Pa}$), $F$ pintaa vastaan kohtisuora voima ($\text{N}$) ja $A$ pinta-ala ($\text{m}^2$). Levossa olevassa nesteessä syvyydellä $h$

```kaavat
hydrostaattinen paine :: p = \rho g h
```

missä $\rho$ on nesteen tiheys ($\text{kg/m}^3$) ja $g = 9{,}81\,\text{m/s}^2$. Hydrostaattinen paine on ylipaine, ja se riippuu vain syvyydestä ja tiheydestä, ei astian muodosta. Kokonaispaine syvyydellä $h$ on $p_0 + \rho g h$, missä $p_0$ on paine pinnalla, yleensä ilmanpaine noin $101\,\text{kPa}$. Paineen aiheuttama voima on aina kohtisuorassa pintaa vastaan.

### Kaasun tila

```kaavat
ideaalikaasun tilanyhtälö :: pV = nRT
```

missä $V$ on tilavuus ($\text{m}^3$), $n$ ainemäärä ($\text{mol}$), $R = 8{,}31\,\tfrac{\text{J}}{\text{mol}\cdot\text{K}}$ ja $T$ lämpötila kelvineinä. Ainemäärä saadaan massasta, $n = m/M$, missä $M$ on moolimassa. Yhtälö pätee harvalle kaasulle, kun paine ei ole kovin suuri eikä lämpötila kovin matala. Kun kaasun määrä pysyy samana,

```kaavat
tilanyhtälö vakioainemäärälle :: \frac{pV}{T} = \text{vakio}
```

eli kahdessa tilassa $\tfrac{p_1 V_1}{T_1} = \tfrac{p_2 V_2}{T_2}$. Siitä saadaan erikoistapaukset: vakiolämpötilassa Boylen laki $p_1V_1 = p_2V_2$, vakiopaineessa $V \propto T$ ja vakiotilavuudessa $p \propto T$. Kelvinlämpötila on

```latex
T = \theta + 273{,}15\,\text{K}
```

missä $\theta$ on celsiuslämpötilan lukuarvo. Absoluuttinen nollapiste saadaan kokeessa jatkamalla $(\theta, p)$- tai $(\theta, V)$-suoraa nollaan. Se on mallin ennuste: todellinen kaasu tiivistyy nesteeksi ennen sitä.

```pysahdy
Miksi suoran jatkaminen nollapaineeseen on vain kaasumallin ennuste?
---
Todellinen kaasu tiivistyy nesteeksi ennen kuin lämpötila laskee absoluuttiseen nollapisteeseen, joten suoran jatkaminen nollaan on kaasumallin ennuste.
```

### Kaasun työ ja lämpövoimakone

Vakiopaineessa laajeneva kaasu tekee työn, ja puristettuun kaasuun tehdään työ

```kaavat
kaasun tekemä laajenemistyö / kaasuun tehty puristustyö :: W = p\Delta V
```

missä $\Delta V$ on tilavuuden muutoksen suuruus ($\text{m}^3$); työ on ($V$, $p$)-kuvaajan alle jäävä pinta-ala. Kaasun tekemää työtä merkitään $W_\text{k}$ ($\text{J}$): vakiopaineessa laajeneva kaasu tekee työn $W_\text{k} = p\Delta V$. MAFY-taulukon kaavassa tätä työtä merkitään $W$. Kaasun sisäenergia muuttuu ensimmäisen pääsäännön mukaan

```kaavat
lämpöopin 1. pääsääntö :: \Delta U = Q + W
```

missä $Q$ on kaasuun siirtynyt lämpö ($\text{J}$) ja $W$ kaasuun tehty työ ($\text{J}$); se on kaasun tekemän työn vastaluku, $W = -W_\text{k}$. Tehtävissä pääsääntö kirjoitetaan siis muodossa $\Delta U = Q - W_\text{k}$: laajeneva kaasu tekee työn $W_\text{k} = p\Delta V$ itse, ja sisäenergia pienenee tämän verran. Puristettaessa kaasuun tehty työ on $W = p\Delta V$ ja kaasun tekemä työ on negatiivinen.

Lämpövoimakone ottaa kierroksessa kuumasta lähteestä lämmön $Q_1$ ($\text{J}$), tekee työn $W_\text{k}$ ($\text{J}$) ja luovuttaa lämmön $Q_2$ ($\text{J}$) kylmempään ympäristöön. Kierroksen lopussa koneen kaasu on samassa tilassa kuin alussa. Koneen hyötysuhde on koneen tekemän työn osuus otetusta lämmöstä. Kaavassa MAFY merkitsee koneen tekemää työtä tunnuksella $W$; se on koneen kaasun kierroksessa tekemä työ $W_\text{k}$.

```kaavat
lämpövoimakoneen hyötysuhde :: \eta = \frac{W}{Q_1}
```

```pysahdy
Miksi lämpövoimakoneen hyötysuhde on aina alle $100\,\%$?
---
Osa otetusta lämmöstä $Q_1$ on luovutettava kylmempään ympäristöön lämpönä $Q_2$, joten työ $W_\text{k}$ on pienempi kuin $Q_1$.
```

Osa lämmöstä on aina luovutettava kylmempään, joten lämpövoimakoneen hyötysuhde jää selvästi alle $100\,\%$:n. Mitä pienempi lämpötilaero $T_1 - T_2$ on kuuman lähteen lämpötilaan $T_1$ nähden, sitä pienemmän osan lämmöstä kone voi muuttaa työksi. Voimalaitoksessa sama lasketaan tehoista: sähköteho jaettuna polttoaineteholla.

<svg data-fig="kone" viewBox="0 0 420 470" role="img" aria-label="Lämpövoimakoneen energiavirrat yhden kierroksen aikana, nuolten leveydet mittakaavassa. Ylhäällä kuuma lähde, jonka lämpötila on T1. Siitä tulee alas koneeseen leveä lämpönuoli Q1 = 1000 J. Koneesta lähtee oikealle kapea vihreä nuoli, työ W_k = 350 J, ja alas kylmempään ympäristöön, jonka lämpötila on T2, lämpönuoli Q2 = 650 J. Lähtevät nuolet ovat yhteensä yhtä leveät kuin tuleva nuoli." style="max-width:100%;font-size:20px">
  <image href="pics/fy9/fy9-kaasut-kone.webp" x="0" y="0" width="420" height="469" preserveAspectRatio="none"/>
  <foreignObject x="143.5" y="31" width="133" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$\text{kuuma lähde } T_1$</div></foreignObject>
  <foreignObject x="222" y="120" width="102" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px;color:#e8590c">$Q_1 = 1000\,\text{J}$</div></foreignObject>
  <foreignObject x="125" y="226" width="50" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$\text{kone}$</div></foreignObject>
  <foreignObject x="187" y="328" width="91" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px;color:#e8590c">$Q_2 = 650\,\text{J}$</div></foreignObject>
  <foreignObject x="230" y="188" width="91" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px;color:#2b8a3e">$W_\text{k} = 350\,\text{J}$</div></foreignObject>
  <foreignObject x="107" y="413" width="206" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$\text{kylmempi ympäristö } T_2$</div></foreignObject>
</svg>

```johda
Lämpövoimakone ottaa kierroksessa kuumasta lähteestä lämmön $Q_1$ ja luovuttaa kylmempään ympäristöön lämmön $Q_2$. Johda työ $W_\text{k}$, jonka kone tekee yhden kierroksen aikana, lämpöjen $Q_1$ ja $Q_2$ avulla.
---
Sovelletaan lämpöopin 1. pääsääntöä muodossa $\Delta U = Q - W_\text{k}$ koneen kaasuun yhden kierroksen ajalta. Kierroksen lopussa kaasu on samassa tilassa kuin alussa, joten sen sisäenergia ei muutu: $\Delta U = 0$.

Kaasuun tulee kierroksessa lämpö $Q_1$, ja siitä lähtee lämpö $Q_2$. Kaasuun siirtynyt lämpö on siis

$$Q = Q_1 - Q_2$$

Kone tekee itse työn $W_\text{k}$ ympäristöönsä, joten kaasuun tehty työ on $-W_\text{k}$, samoin kuin laajenemisessa. Sijoitetaan pääsääntöön:

$$0 = (Q_1 - Q_2) - W_\text{k}$$

Ratkaistaan koneen työ:

$$W_\text{k} = Q_1 - Q_2$$

Tulos on energian säilyminen: kuvassa tuleva lämpö $Q_1$ jakautuu työksi $W_\text{k}$ ja luovutetuksi lämmöksi $Q_2$.
```

## Yleisiä virheitä {Virheet}

- **Celsiusasteet suhteessa.** $20\,{}^\circ\text{C}$:sta $40\,{}^\circ\text{C}$:seen lämmitetyn kaasun paine kasvaa vain noin $7\,\%$, ei kaksinkertaiseksi: $313\,\text{K} : 293\,\text{K} \approx 1{,}07$.
- **Ylipaine kaasulakiin.** Mittarin lukema ei ole kaasun paine. Lisää ilmanpaine ennen laskua ja vähennä se vasta lopuksi, jos kysytään mittarin lukemaa.
- **Yksiköt sekaisin.** Tilanyhtälössä paine on pascaleina ja tilavuus kuutiometreinä. Kilopascalit ja litrat käyvät yhdessä, koska $1\,\text{kPa} \cdot 1\,\textsf{l} = 1\,\text{J}$, mutta kilopascalit ja kuutiometrit antavat tuhatkertaisen virheen.
- **Paine ja voima sekaisin.** Sama voima pienelle alalle antaa suuren paineen. Paineesta saadaan voima vasta kertomalla alalla.
- **Imu vetää.** Imukuppi tai pilli ei vedä mitään: ulkoilman paine työntää, kun sisällä paine on pienempi.
- **Lämpövoimakone voisi muuttaa kaiken lämmön työksi.** Kitkan poistaminen ei auta: lämpöä $Q_2$ ei voi välttää.

## Kertaa tarvittaessa {Kertaa}

- Paine, ylipaine ja paine syvyydellä: [*Paine ja hydrostaattinen paine*](fy3-4.html).
- Boylen laki ja kaasujen tilanmuutokset: [*Kaasujen tilanmuutokset ja Boylen laki*](fy3-9.html). Ainemäärä ja tilanyhtälö: [*Ideaalikaasun tilanyhtälö*](fy3-10.html).
- Suoran jatkaminen nollaan ja sen epävarmuus: [*Absoluuttisen nollapisteen määrittäminen*](fy3-13.html).
- Kaasun työ, lämpövoimakone ja lämpöpumppu: [*Kaasun tekemä työ ja lämpövoimakone*](fy3-11.html). Voimalaitoksen hyötysuhde: [*Energiantuotanto ja voimalaitosten hyötysuhde*](fy3-15.html).
