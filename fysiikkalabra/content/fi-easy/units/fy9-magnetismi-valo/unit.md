# Magnetismi, induktio ja valo

> **Miksi** saaren mökeille tuleva sähkö kulkee merikaapelissa $20\,\text{kV}$:n jännitteellä, vaikka mökeissä käytetään $230\,\text{V}$:n jännitettä?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Kuvitus: saaristomaisema poikkileikkauksena iltahämärässä. Vasemmalla on mantereen ranta. Siellä on voimajohdon pylväs ja harmaa muuntamo. Muuntamosta lähtee tumma merikaapeli. Kaapeli laskeutuu kalliorantaa pitkin meren pohjaan, kulkee veden alla hiekkapohjaa pitkin ja nousee oikealla saareen. Saaressa on toinen pieni muuntamo ja punainen mökki. Mökin ikkunasta loistaa valo. Mökin takana on koivu ja kuusi. Taivaanrannassa näkyy kaukaisia saaria." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-magnetismi-valo-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Ydinajatus

Moduulin ilmiöt liittyvät kahteen kenttään. **Magneettikenttä** $\overline{B}$ ei vaikuta levossa olevaan varaukseen. Liikkuvaan varaukseen ja virtajohtimeen se kohdistaa voiman, kun liike tai virta ei ole kentän suuntainen. Kohdistaa tarkoittaa, että voima vaikuttaa niihin. Voima on kohtisuorassa sekä liikettä että kenttää vastaan. **Muuttuva magneettivuo** synnyttää jännitteen. Magneettivuo kertoo, kuinka paljon magneettikenttää kulkee pinnan läpi. Generaattori, muuntaja, induktioliesi ja pyörrevirtajarru toimivat tämän ilmiön avulla. Sähkökenttä ja magneettikenttä voivat muuttua ja synnyttää toisensa. Silloin syntyy **sähkömagneettinen aalto**. Sen näkyvä osa on valo.

```pysahdy
Mitä käämin magneettivuolle täytyy tapahtua, jotta käämiin indusoituu jännite?
---
Magneettivuon täytyy muuttua. Jos vuo pysyy samana, jännitettä ei synny.
```

<svg data-fig="kartta" viewBox="0 0 344 786" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Tee ensin kuva ja merkitse suunnat, ja katso sitten, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin vieressä on kuva; paperin sisään suuntautuva magneettikenttä on piirretty rasteina. Hiukkanen liikkuu kentässä: magneettinen voima on varaus kertaa nopeus kertaa kohtisuora magneettivuon tiheys. Kuvassa positiivinen hiukkanen liikkuu nopeudella v kentässä B ja voima F M on kohtisuorassa nopeutta vastaan. Virtajohdin kentässä: voima on virta kertaa johtimen pituus kertaa kohtisuora magneettivuon tiheys. Kuvassa johtimessa kulkee virta I kentässä B ja voima F M on kohtisuorassa johdinta vastaan. Hiukkanen kiertää ympyrää: magneettinen voima on keskeisvoima, ja säde on massa kertaa nopeus jaettuna varauksen ja magneettivuon tiheyden tulolla. Kuvassa hiukkanen kiertää kentässä ympyrärataa, nopeus v on tangentin suuntainen ja voima F M osoittaa keskipisteeseen. Magneettivuo muuttuu: käämiin indusoituva jännite on miinus kierrosluku kertaa vuon muutos jaettuna ajalla. Kuvassa magneetti liikkuu nopeudella v kohti käämiä ja käämin läpi menevä vuo Φ muuttuu, jolloin indusoituu jännite e. Muuntaja: kierroslukujen suhde on jännitteiden suhde. Kuvassa on rautasydän ja sen ympärillä kaksi käämiä, kierrosluvut N yksi ja N kaksi ja jännitteet U yksi ja U kaksi. Generaattori pyörii: indusoituvan jännitteen huippuarvo on kierrosluku kertaa pinta-ala kertaa magneettivuon tiheys kertaa kaksi pii kertaa taajuus. Kuvassa suorakulmainen kela, pinta-ala A, pyörii kulmanopeudella omega magneettikentässä B. Pyörimisakseli on kelan tasossa ja kohtisuorassa kenttää B vastaan. Valo kulkee aineesta toiseen: taittumisessa käytetään Snellin lakia. Kuvassa valo tulee aineesta n yksi aineeseen n kaksi tulokulmalla alfa ja taittuu kulmaan beeta pinnan normaaliin nähden. Valo ei pääse ulos aineesta: kokonaisheijastuksen rajakulman sini on taitekertoimien suhde. Kuvassa valo osuu aineesta n yksi rajapintaan rajakulmalla alfa r ja heijastuu takaisin. Valo osuu hilaan: hilayhtälö on rakovälin ja kulman sinin tulo yhtä suuri kuin kertaluku kertaa aallonpituus. Kuvassa valo osuu hilaan, jonka rakoväli on d, ja taipuu suuntaan, jonka kulma on alfa." class="fig-rows1" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="336" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="4" y="27" width="336" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{kuva ja suunnat ensin, sitten tunnusmerkki}$</div></foreignObject>
  <path d="M4,51.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,56)">
  <path d="M2.5,5.5 l5,5 M2.5,10.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2.5,24.5 l5,5 M2.5,29.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2.5,59.5 l5,5 M2.5,64.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M33.5,24.5 l5,5 M33.5,29.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M33.5,59.5 l5,5 M33.5,64.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,24.5 l5,5 M57.5,29.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,59.5 l5,5 M57.5,64.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="18" cy="46" r="6" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M15,46 h6 M18,43 v6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M25,46 L43,46" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M38.2,43.4 L43,46 L38.2,48.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="45" y="39" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M18,39 L18,14" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M15.4,18.8 L18,14 L20.6,18.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="13" y="0" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}_\text{M}$</div></foreignObject>
  <foreignObject x="49" y="2" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{B}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="64" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{hiukkanen liikkuu kentässä}$</div></foreignObject>
  <foreignObject x="78" y="89" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{voima}$</div></foreignObject>
  <rect x="162" y="87" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="166" y="88.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\text{M} = QvB_\perp$</div></foreignObject>
  <path d="M4,123.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,128)">
  <path d="M2.5,4.5 l5,5 M2.5,9.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2.5,21.5 l5,5 M2.5,26.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M14.5,55.5 l5,5 M14.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M30.5,55.5 l5,5 M30.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M46.5,55.5 l5,5 M46.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,21.5 l5,5 M57.5,26.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M15.5,21.5 l5,5 M15.5,26.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="2" y="38" width="60" height="9" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M10,42.5 L40,42.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M35.2,39.9 L40,42.5 L35.2,45.1" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="24" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  <path d="M30,38 L30,13" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M27.4,17.8 L30,13 L32.6,17.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="21" y="-1" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}_\text{M}$</div></foreignObject>
  <foreignObject x="48" y="2" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{B}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="136" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{virtajohdin kentässä}$</div></foreignObject>
  <foreignObject x="78" y="161" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{voima}$</div></foreignObject>
  <rect x="162" y="159" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="166" y="160.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\text{M} = I\ell B_\perp$</div></foreignObject>
  <path d="M4,195.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,206)">
  <path d="M1.5,2.5 l5,5 M1.5,7.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,2.5 l5,5 M57.5,7.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M1.5,57.5 l5,5 M1.5,62.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,21.5 l5,5 M57.5,26.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="30" cy="29" r="21" fill="none" stroke="#1a4b2e" stroke-width="1.2"/>
  <circle cx="30" cy="50" r="5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M27,50 h6 M30,47 v6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M36,50 L53,50" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M48.2,47.4 L53,50 L48.2,52.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="51" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M30,44 L30,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M27.4,36.8 L30,32 L32.6,36.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="31" y="29" width="20" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}_\text{M}$</div></foreignObject>
  <path d="M30,29 L45.1,13.9" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="30" cy="29" r="1.8" fill="#1a4b2e"/>
  <foreignObject x="30" y="10" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$r$</div></foreignObject>
  </g>
  <foreignObject x="78" y="200" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{hiukkanen kiertää ympyrää}$</div></foreignObject>
  <foreignObject x="78" y="225" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{keskeisvoima}$</div></foreignObject>
  <rect x="78" y="250" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="251.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$r = mv/(QB)$</div></foreignObject>
  <path d="M4,279.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,290)">
  <rect x="2" y="24" width="14" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="16" y="24" width="14" height="16" rx="1" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="4" y="26" width="10" height="12" rx="2" fill="#ffffff"/>
  <rect x="18" y="26" width="10" height="12" rx="2" fill="#ffffff"/>
  <foreignObject x="2.5" y="25" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N$</div></foreignObject>
  <foreignObject x="18.5" y="25" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$S$</div></foreignObject>
  <path d="M8,16 L28,16" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M23.2,13.4 L28,16 L23.2,18.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="11" y="-1" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M38,18 q9,14 0,28" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M45,18 q9,14 0,28" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M52,18 q9,14 0,28" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M38,46 V55 M52,46 V55" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="40.5" y="2" width="11" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Phi$</div></foreignObject>
  <foreignObject x="41" y="52" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$e$</div></foreignObject>
  </g>
  <foreignObject x="78" y="284" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{magneettivuo muuttuu}$</div></foreignObject>
  <foreignObject x="78" y="309" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{induktio}$</div></foreignObject>
  <rect x="78" y="334" width="170" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="335.5" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$e = -N\Delta\Phi/\Delta t$</div></foreignObject>
  <path d="M4,363.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,374)">
  <path d="M18,10 H46 V46 H18 Z" fill="none" stroke="#7d9a86" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13,17 L23,21" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M41,21 L51,17" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13,25 L23,29" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M41,29 L51,25" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13,33 L23,37" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M41,37 L51,33" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="-2" y="20" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N_1$</div></foreignObject>
  <foreignObject x="50" y="20" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N_2$</div></foreignObject>
  <foreignObject x="2" y="51" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U_1$</div></foreignObject>
  <foreignObject x="46" y="51" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="368" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{muuntaja}$</div></foreignObject>
  <foreignObject x="78" y="393" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kierrokset ja jännite}$</div></foreignObject>
  <rect x="78" y="418" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="419.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$N_1/N_2 = U_1/U_2$</div></foreignObject>
  <path d="M4,447.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,458)">
  <path d="M3.5,4.5 l5,5 M3.5,9.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M21.5,4.5 l5,5 M21.5,9.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M3.5,55.5 l5,5 M3.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M21.5,55.5 l5,5 M21.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M39.5,55.5 l5,5 M39.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,55.5 l5,5 M57.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,4.5 l5,5 M57.5,9.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="8" y="16" width="34" height="34" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="2.5"/>
  <path d="M1,33 H63" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <foreignObject x="20" y="17" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  <path d="M56.8,41.7 A5.5,10 0 1 1 59.4,31.3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M62.7,28.0 L59.4,31.3 L57.0,27.3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="51.5" y="10" width="11" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\omega$</div></foreignObject>
  <foreignObject x="35" y="1" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{B}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="452" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{generaattori pyörii}$</div></foreignObject>
  <foreignObject x="78" y="477" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{huippujännite}$</div></foreignObject>
  <rect x="78" y="502" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="503.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$u_0 = NAB\,2\pi f$</div></foreignObject>
  <path d="M4,531.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,542)">
  <rect x="1" y="32" width="62" height="30" fill="#dfe6d5"/>
  <path d="M1,32 H63" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,6 V60" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M8,8 L32,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M30.5,26.7 L32,32 L26.7,30.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,32 L47.5,56.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M47.0,51.1 L47.5,56.5 L42.6,53.9" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="20" y="6" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\alpha$</div></foreignObject>
  <foreignObject x="34" y="48" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\beta$</div></foreignObject>
  <foreignObject x="47" y="5" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$n_1$</div></foreignObject>
  <foreignObject x="47" y="46" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$n_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="536" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{valo kulkee aineesta toiseen}$</div></foreignObject>
  <foreignObject x="78" y="561" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{taittuminen}$</div></foreignObject>
  <rect x="78" y="586" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="587.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\text{Snellin laki}$</div></foreignObject>
  <path d="M4,615.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,626)">
  <rect x="1" y="32" width="62" height="30" fill="#dfe6d5"/>
  <path d="M1,32 H63" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,6 V60" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M5,56 L32,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M26.6,33.3 L32,32 L30.2,37.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,32 L59,56" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M56.9,50.9 L59,56 L53.4,54.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,45 A13,13 0 0 1 22.3,40.7" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="15" y="48" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\alpha_\text{r}$</div></foreignObject>
  <foreignObject x="47" y="5" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$n_2$</div></foreignObject>
  <foreignObject x="0" y="34" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$n_1$</div></foreignObject>
  </g>
  <foreignObject x="78" y="620" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{valo ei pääse ulos aineesta}$</div></foreignObject>
  <foreignObject x="78" y="645" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kokonaisheijastus}$</div></foreignObject>
  <rect x="78" y="670" width="170" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="671.5" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\sin\alpha_\text{r} = n_2/n_1$</div></foreignObject>
  <path d="M4,699.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,710)">
  <path d="M24,4 V15 M24,23 V28 M24,36 V41 M24,49 V60" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M1,40 L20,40" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M15.2,37.4 L20,40 L15.2,42.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M28,40 L62,40" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,37.4 L62,40 L57.2,42.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M28,40 L58,18" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M52.5,18.7 L58,18 L55.7,23.0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M46,40 A18,18 0 0 0 42.6,29.4" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="25" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\alpha$</div></foreignObject>
  <path d="M16,19 V32 M13,19 h6 M13,32 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="3.5" y="18" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$d$</div></foreignObject>
  </g>
  <foreignObject x="78" y="704" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{valo osuu hilaan}$</div></foreignObject>
  <foreignObject x="78" y="729" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{interferenssi}$</div></foreignObject>
  <rect x="78" y="754" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="755.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$d\sin\alpha = n\lambda$</div></foreignObject>
  <path d="M4,783.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-2" viewBox="0 0 702 440" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Tee ensin kuva ja merkitse suunnat, ja katso sitten, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin vieressä on kuva; paperin sisään suuntautuva magneettikenttä on piirretty rasteina. Hiukkanen liikkuu kentässä: magneettinen voima on varaus kertaa nopeus kertaa kohtisuora magneettivuon tiheys. Kuvassa positiivinen hiukkanen liikkuu nopeudella v kentässä B ja voima F M on kohtisuorassa nopeutta vastaan. Virtajohdin kentässä: voima on virta kertaa johtimen pituus kertaa kohtisuora magneettivuon tiheys. Kuvassa johtimessa kulkee virta I kentässä B ja voima F M on kohtisuorassa johdinta vastaan. Hiukkanen kiertää ympyrää: magneettinen voima on keskeisvoima, ja säde on massa kertaa nopeus jaettuna varauksen ja magneettivuon tiheyden tulolla. Kuvassa hiukkanen kiertää kentässä ympyrärataa, nopeus v on tangentin suuntainen ja voima F M osoittaa keskipisteeseen. Magneettivuo muuttuu: käämiin indusoituva jännite on miinus kierrosluku kertaa vuon muutos jaettuna ajalla. Kuvassa magneetti liikkuu nopeudella v kohti käämiä ja käämin läpi menevä vuo Φ muuttuu, jolloin indusoituu jännite e. Muuntaja: kierroslukujen suhde on jännitteiden suhde. Kuvassa on rautasydän ja sen ympärillä kaksi käämiä, kierrosluvut N yksi ja N kaksi ja jännitteet U yksi ja U kaksi. Generaattori pyörii: indusoituvan jännitteen huippuarvo on kierrosluku kertaa pinta-ala kertaa magneettivuon tiheys kertaa kaksi pii kertaa taajuus. Kuvassa suorakulmainen kela, pinta-ala A, pyörii kulmanopeudella omega magneettikentässä B. Pyörimisakseli on kelan tasossa ja kohtisuorassa kenttää B vastaan. Valo kulkee aineesta toiseen: taittumisessa käytetään Snellin lakia. Kuvassa valo tulee aineesta n yksi aineeseen n kaksi tulokulmalla alfa ja taittuu kulmaan beeta pinnan normaaliin nähden. Valo ei pääse ulos aineesta: kokonaisheijastuksen rajakulman sini on taitekertoimien suhde. Kuvassa valo osuu aineesta n yksi rajapintaan rajakulmalla alfa r ja heijastuu takaisin. Valo osuu hilaan: hilayhtälö on rakovälin ja kulman sinin tulo yhtä suuri kuin kertaluku kertaa aallonpituus. Kuvassa valo osuu hilaan, jonka rakoväli on d, ja taipuu suuntaan, jonka kulma on alfa." class="fig-rows2" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="223" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="233" y="4" width="465" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{kuva ja suunnat ensin, sitten tunnusmerkki}$</div></foreignObject>
  <path d="M4,29.5 h694" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,34)">
  <path d="M2.5,5.5 l5,5 M2.5,10.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2.5,24.5 l5,5 M2.5,29.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2.5,59.5 l5,5 M2.5,64.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M33.5,24.5 l5,5 M33.5,29.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M33.5,59.5 l5,5 M33.5,64.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,24.5 l5,5 M57.5,29.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,59.5 l5,5 M57.5,64.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="18" cy="46" r="6" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M15,46 h6 M18,43 v6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M25,46 L43,46" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M38.2,43.4 L43,46 L38.2,48.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="45" y="39" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M18,39 L18,14" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M15.4,18.8 L18,14 L20.6,18.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="13" y="0" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}_\text{M}$</div></foreignObject>
  <foreignObject x="49" y="2" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{B}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="42" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{hiukkanen liikkuu kentässä}$</div></foreignObject>
  <foreignObject x="78" y="67" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{voima}$</div></foreignObject>
  <rect x="162" y="65" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="166" y="66.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\text{M} = QvB_\perp$</div></foreignObject>
  <path d="M4,101.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,34)">
  <path d="M2.5,4.5 l5,5 M2.5,9.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2.5,21.5 l5,5 M2.5,26.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M14.5,55.5 l5,5 M14.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M30.5,55.5 l5,5 M30.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M46.5,55.5 l5,5 M46.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,21.5 l5,5 M57.5,26.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M15.5,21.5 l5,5 M15.5,26.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="2" y="38" width="60" height="9" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M10,42.5 L40,42.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M35.2,39.9 L40,42.5 L35.2,45.1" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="24" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  <path d="M30,38 L30,13" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M27.4,17.8 L30,13 L32.6,17.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="21" y="-1" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}_\text{M}$</div></foreignObject>
  <foreignObject x="48" y="2" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{B}$</div></foreignObject>
  </g>
  <foreignObject x="436" y="42" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{virtajohdin kentässä}$</div></foreignObject>
  <foreignObject x="436" y="67" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{voima}$</div></foreignObject>
  <rect x="520" y="65" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="524" y="66.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\text{M} = I\ell B_\perp$</div></foreignObject>
  <path d="M362,101.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,112)">
  <path d="M1.5,2.5 l5,5 M1.5,7.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,2.5 l5,5 M57.5,7.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M1.5,57.5 l5,5 M1.5,62.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,21.5 l5,5 M57.5,26.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="30" cy="29" r="21" fill="none" stroke="#1a4b2e" stroke-width="1.2"/>
  <circle cx="30" cy="50" r="5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M27,50 h6 M30,47 v6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M36,50 L53,50" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M48.2,47.4 L53,50 L48.2,52.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="51" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M30,44 L30,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M27.4,36.8 L30,32 L32.6,36.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="31" y="29" width="20" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}_\text{M}$</div></foreignObject>
  <path d="M30,29 L45.1,13.9" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="30" cy="29" r="1.8" fill="#1a4b2e"/>
  <foreignObject x="30" y="10" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$r$</div></foreignObject>
  </g>
  <foreignObject x="78" y="106" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{hiukkanen kiertää ympyrää}$</div></foreignObject>
  <foreignObject x="78" y="131" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{keskeisvoima}$</div></foreignObject>
  <rect x="78" y="156" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="157.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$r = mv/(QB)$</div></foreignObject>
  <path d="M4,185.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,112)">
  <rect x="2" y="24" width="14" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="16" y="24" width="14" height="16" rx="1" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="4" y="26" width="10" height="12" rx="2" fill="#ffffff"/>
  <rect x="18" y="26" width="10" height="12" rx="2" fill="#ffffff"/>
  <foreignObject x="2.5" y="25" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N$</div></foreignObject>
  <foreignObject x="18.5" y="25" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$S$</div></foreignObject>
  <path d="M8,16 L28,16" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M23.2,13.4 L28,16 L23.2,18.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="11" y="-1" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M38,18 q9,14 0,28" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M45,18 q9,14 0,28" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M52,18 q9,14 0,28" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M38,46 V55 M52,46 V55" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="40.5" y="2" width="11" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Phi$</div></foreignObject>
  <foreignObject x="41" y="52" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$e$</div></foreignObject>
  </g>
  <foreignObject x="436" y="106" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{magneettivuo muuttuu}$</div></foreignObject>
  <foreignObject x="436" y="131" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{induktio}$</div></foreignObject>
  <rect x="436" y="156" width="170" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="157.5" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$e = -N\Delta\Phi/\Delta t$</div></foreignObject>
  <path d="M362,185.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,196)">
  <path d="M18,10 H46 V46 H18 Z" fill="none" stroke="#7d9a86" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13,17 L23,21" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M41,21 L51,17" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13,25 L23,29" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M41,29 L51,25" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13,33 L23,37" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M41,37 L51,33" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="-2" y="20" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N_1$</div></foreignObject>
  <foreignObject x="50" y="20" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N_2$</div></foreignObject>
  <foreignObject x="2" y="51" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U_1$</div></foreignObject>
  <foreignObject x="46" y="51" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="190" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{muuntaja}$</div></foreignObject>
  <foreignObject x="78" y="215" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kierrokset ja jännite}$</div></foreignObject>
  <rect x="78" y="240" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="241.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$N_1/N_2 = U_1/U_2$</div></foreignObject>
  <path d="M4,269.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,196)">
  <path d="M3.5,4.5 l5,5 M3.5,9.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M21.5,4.5 l5,5 M21.5,9.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M3.5,55.5 l5,5 M3.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M21.5,55.5 l5,5 M21.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M39.5,55.5 l5,5 M39.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,55.5 l5,5 M57.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,4.5 l5,5 M57.5,9.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="8" y="16" width="34" height="34" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="2.5"/>
  <path d="M1,33 H63" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <foreignObject x="20" y="17" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  <path d="M56.8,41.7 A5.5,10 0 1 1 59.4,31.3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M62.7,28.0 L59.4,31.3 L57.0,27.3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="51.5" y="10" width="11" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\omega$</div></foreignObject>
  <foreignObject x="35" y="1" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{B}$</div></foreignObject>
  </g>
  <foreignObject x="436" y="190" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{generaattori pyörii}$</div></foreignObject>
  <foreignObject x="436" y="215" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{huippujännite}$</div></foreignObject>
  <rect x="436" y="240" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="241.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$u_0 = NAB\,2\pi f$</div></foreignObject>
  <path d="M362,269.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,280)">
  <rect x="1" y="32" width="62" height="30" fill="#dfe6d5"/>
  <path d="M1,32 H63" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,6 V60" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M8,8 L32,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M30.5,26.7 L32,32 L26.7,30.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,32 L47.5,56.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M47.0,51.1 L47.5,56.5 L42.6,53.9" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="20" y="6" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\alpha$</div></foreignObject>
  <foreignObject x="34" y="48" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\beta$</div></foreignObject>
  <foreignObject x="47" y="5" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$n_1$</div></foreignObject>
  <foreignObject x="47" y="46" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$n_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="274" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{valo kulkee aineesta toiseen}$</div></foreignObject>
  <foreignObject x="78" y="299" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{taittuminen}$</div></foreignObject>
  <rect x="78" y="324" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="325.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\text{Snellin laki}$</div></foreignObject>
  <path d="M4,353.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,280)">
  <rect x="1" y="32" width="62" height="30" fill="#dfe6d5"/>
  <path d="M1,32 H63" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,6 V60" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M5,56 L32,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M26.6,33.3 L32,32 L30.2,37.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,32 L59,56" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M56.9,50.9 L59,56 L53.4,54.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,45 A13,13 0 0 1 22.3,40.7" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="15" y="48" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\alpha_\text{r}$</div></foreignObject>
  <foreignObject x="47" y="5" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$n_2$</div></foreignObject>
  <foreignObject x="0" y="34" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$n_1$</div></foreignObject>
  </g>
  <foreignObject x="436" y="274" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{valo ei pääse ulos aineesta}$</div></foreignObject>
  <foreignObject x="436" y="299" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kokonaisheijastus}$</div></foreignObject>
  <rect x="436" y="324" width="170" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="325.5" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\sin\alpha_\text{r} = n_2/n_1$</div></foreignObject>
  <path d="M362,353.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,364)">
  <path d="M24,4 V15 M24,23 V28 M24,36 V41 M24,49 V60" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M1,40 L20,40" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M15.2,37.4 L20,40 L15.2,42.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M28,40 L62,40" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,37.4 L62,40 L57.2,42.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M28,40 L58,18" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M52.5,18.7 L58,18 L55.7,23.0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M46,40 A18,18 0 0 0 42.6,29.4" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="25" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\alpha$</div></foreignObject>
  <path d="M16,19 V32 M13,19 h6 M13,32 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="3.5" y="18" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$d$</div></foreignObject>
  </g>
  <foreignObject x="78" y="358" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{valo osuu hilaan}$</div></foreignObject>
  <foreignObject x="78" y="383" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{interferenssi}$</div></foreignObject>
  <rect x="78" y="408" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="409.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$d\sin\alpha = n\lambda$</div></foreignObject>
  <path d="M4,437.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-3" viewBox="0 0 1060 284" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Tee ensin kuva ja merkitse suunnat, ja katso sitten, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin vieressä on kuva; paperin sisään suuntautuva magneettikenttä on piirretty rasteina. Hiukkanen liikkuu kentässä: magneettinen voima on varaus kertaa nopeus kertaa kohtisuora magneettivuon tiheys. Kuvassa positiivinen hiukkanen liikkuu nopeudella v kentässä B ja voima F M on kohtisuorassa nopeutta vastaan. Virtajohdin kentässä: voima on virta kertaa johtimen pituus kertaa kohtisuora magneettivuon tiheys. Kuvassa johtimessa kulkee virta I kentässä B ja voima F M on kohtisuorassa johdinta vastaan. Hiukkanen kiertää ympyrää: magneettinen voima on keskeisvoima, ja säde on massa kertaa nopeus jaettuna varauksen ja magneettivuon tiheyden tulolla. Kuvassa hiukkanen kiertää kentässä ympyrärataa, nopeus v on tangentin suuntainen ja voima F M osoittaa keskipisteeseen. Magneettivuo muuttuu: käämiin indusoituva jännite on miinus kierrosluku kertaa vuon muutos jaettuna ajalla. Kuvassa magneetti liikkuu nopeudella v kohti käämiä ja käämin läpi menevä vuo Φ muuttuu, jolloin indusoituu jännite e. Muuntaja: kierroslukujen suhde on jännitteiden suhde. Kuvassa on rautasydän ja sen ympärillä kaksi käämiä, kierrosluvut N yksi ja N kaksi ja jännitteet U yksi ja U kaksi. Generaattori pyörii: indusoituvan jännitteen huippuarvo on kierrosluku kertaa pinta-ala kertaa magneettivuon tiheys kertaa kaksi pii kertaa taajuus. Kuvassa suorakulmainen kela, pinta-ala A, pyörii kulmanopeudella omega magneettikentässä B. Pyörimisakseli on kelan tasossa ja kohtisuorassa kenttää B vastaan. Valo kulkee aineesta toiseen: taittumisessa käytetään Snellin lakia. Kuvassa valo tulee aineesta n yksi aineeseen n kaksi tulokulmalla alfa ja taittuu kulmaan beeta pinnan normaaliin nähden. Valo ei pääse ulos aineesta: kokonaisheijastuksen rajakulman sini on taitekertoimien suhde. Kuvassa valo osuu aineesta n yksi rajapintaan rajakulmalla alfa r ja heijastuu takaisin. Valo osuu hilaan: hilayhtälö on rakovälin ja kulman sinin tulo yhtä suuri kuin kertaluku kertaa aallonpituus. Kuvassa valo osuu hilaan, jonka rakoväli on d, ja taipuu suuntaan, jonka kulma on alfa." class="fig-rows3" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="223" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="233" y="4" width="823" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{kuva ja suunnat ensin, sitten tunnusmerkki}$</div></foreignObject>
  <path d="M4,29.5 h1052" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,40)">
  <path d="M2.5,5.5 l5,5 M2.5,10.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2.5,24.5 l5,5 M2.5,29.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2.5,59.5 l5,5 M2.5,64.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M33.5,24.5 l5,5 M33.5,29.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M33.5,59.5 l5,5 M33.5,64.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,24.5 l5,5 M57.5,29.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,59.5 l5,5 M57.5,64.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="18" cy="46" r="6" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M15,46 h6 M18,43 v6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M25,46 L43,46" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M38.2,43.4 L43,46 L38.2,48.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="45" y="39" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M18,39 L18,14" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M15.4,18.8 L18,14 L20.6,18.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="13" y="0" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}_\text{M}$</div></foreignObject>
  <foreignObject x="49" y="2" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{B}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="48" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{hiukkanen liikkuu kentässä}$</div></foreignObject>
  <foreignObject x="78" y="73" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{voima}$</div></foreignObject>
  <rect x="162" y="71" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="166" y="72.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\text{M} = QvB_\perp$</div></foreignObject>
  <path d="M4,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,40)">
  <path d="M2.5,4.5 l5,5 M2.5,9.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2.5,21.5 l5,5 M2.5,26.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M14.5,55.5 l5,5 M14.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M30.5,55.5 l5,5 M30.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M46.5,55.5 l5,5 M46.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,21.5 l5,5 M57.5,26.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M15.5,21.5 l5,5 M15.5,26.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="2" y="38" width="60" height="9" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M10,42.5 L40,42.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M35.2,39.9 L40,42.5 L35.2,45.1" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="24" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  <path d="M30,38 L30,13" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M27.4,17.8 L30,13 L32.6,17.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="21" y="-1" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}_\text{M}$</div></foreignObject>
  <foreignObject x="48" y="2" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{B}$</div></foreignObject>
  </g>
  <foreignObject x="436" y="48" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{virtajohdin kentässä}$</div></foreignObject>
  <foreignObject x="436" y="73" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{voima}$</div></foreignObject>
  <rect x="520" y="71" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="524" y="72.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\text{M} = I\ell B_\perp$</div></foreignObject>
  <path d="M362,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,40)">
  <path d="M1.5,2.5 l5,5 M1.5,7.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,2.5 l5,5 M57.5,7.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M1.5,57.5 l5,5 M1.5,62.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,21.5 l5,5 M57.5,26.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="30" cy="29" r="21" fill="none" stroke="#1a4b2e" stroke-width="1.2"/>
  <circle cx="30" cy="50" r="5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M27,50 h6 M30,47 v6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M36,50 L53,50" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M48.2,47.4 L53,50 L48.2,52.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="51" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M30,44 L30,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M27.4,36.8 L30,32 L32.6,36.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="31" y="29" width="20" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}_\text{M}$</div></foreignObject>
  <path d="M30,29 L45.1,13.9" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="30" cy="29" r="1.8" fill="#1a4b2e"/>
  <foreignObject x="30" y="10" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$r$</div></foreignObject>
  </g>
  <foreignObject x="794" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{hiukkanen kiertää ympyrää}$</div></foreignObject>
  <foreignObject x="794" y="59" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{keskeisvoima}$</div></foreignObject>
  <rect x="794" y="84" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="85.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$r = mv/(QB)$</div></foreignObject>
  <path d="M720,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,124)">
  <rect x="2" y="24" width="14" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="16" y="24" width="14" height="16" rx="1" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="4" y="26" width="10" height="12" rx="2" fill="#ffffff"/>
  <rect x="18" y="26" width="10" height="12" rx="2" fill="#ffffff"/>
  <foreignObject x="2.5" y="25" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N$</div></foreignObject>
  <foreignObject x="18.5" y="25" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$S$</div></foreignObject>
  <path d="M8,16 L28,16" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M23.2,13.4 L28,16 L23.2,18.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="11" y="-1" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M38,18 q9,14 0,28" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M45,18 q9,14 0,28" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M52,18 q9,14 0,28" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M38,46 V55 M52,46 V55" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="40.5" y="2" width="11" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Phi$</div></foreignObject>
  <foreignObject x="41" y="52" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$e$</div></foreignObject>
  </g>
  <foreignObject x="78" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{magneettivuo muuttuu}$</div></foreignObject>
  <foreignObject x="78" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{induktio}$</div></foreignObject>
  <rect x="78" y="168" width="170" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="169.5" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$e = -N\Delta\Phi/\Delta t$</div></foreignObject>
  <path d="M4,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,124)">
  <path d="M18,10 H46 V46 H18 Z" fill="none" stroke="#7d9a86" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13,17 L23,21" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M41,21 L51,17" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13,25 L23,29" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M41,29 L51,25" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13,33 L23,37" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M41,37 L51,33" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="-2" y="20" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N_1$</div></foreignObject>
  <foreignObject x="50" y="20" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N_2$</div></foreignObject>
  <foreignObject x="2" y="51" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U_1$</div></foreignObject>
  <foreignObject x="46" y="51" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U_2$</div></foreignObject>
  </g>
  <foreignObject x="436" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{muuntaja}$</div></foreignObject>
  <foreignObject x="436" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kierrokset ja jännite}$</div></foreignObject>
  <rect x="436" y="168" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="169.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$N_1/N_2 = U_1/U_2$</div></foreignObject>
  <path d="M362,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,124)">
  <path d="M3.5,4.5 l5,5 M3.5,9.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M21.5,4.5 l5,5 M21.5,9.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M3.5,55.5 l5,5 M3.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M21.5,55.5 l5,5 M21.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M39.5,55.5 l5,5 M39.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,55.5 l5,5 M57.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,4.5 l5,5 M57.5,9.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="8" y="16" width="34" height="34" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="2.5"/>
  <path d="M1,33 H63" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <foreignObject x="20" y="17" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  <path d="M56.8,41.7 A5.5,10 0 1 1 59.4,31.3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M62.7,28.0 L59.4,31.3 L57.0,27.3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="51.5" y="10" width="11" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\omega$</div></foreignObject>
  <foreignObject x="35" y="1" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{B}$</div></foreignObject>
  </g>
  <foreignObject x="794" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{generaattori pyörii}$</div></foreignObject>
  <foreignObject x="794" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{huippujännite}$</div></foreignObject>
  <rect x="794" y="168" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="169.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$u_0 = NAB\,2\pi f$</div></foreignObject>
  <path d="M720,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,208)">
  <rect x="1" y="32" width="62" height="30" fill="#dfe6d5"/>
  <path d="M1,32 H63" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,6 V60" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M8,8 L32,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M30.5,26.7 L32,32 L26.7,30.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,32 L47.5,56.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M47.0,51.1 L47.5,56.5 L42.6,53.9" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="20" y="6" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\alpha$</div></foreignObject>
  <foreignObject x="34" y="48" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\beta$</div></foreignObject>
  <foreignObject x="47" y="5" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$n_1$</div></foreignObject>
  <foreignObject x="47" y="46" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$n_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="202" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{valo kulkee aineesta toiseen}$</div></foreignObject>
  <foreignObject x="78" y="227" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{taittuminen}$</div></foreignObject>
  <rect x="78" y="252" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="253.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\text{Snellin laki}$</div></foreignObject>
  <path d="M4,281.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,208)">
  <rect x="1" y="32" width="62" height="30" fill="#dfe6d5"/>
  <path d="M1,32 H63" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,6 V60" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M5,56 L32,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M26.6,33.3 L32,32 L30.2,37.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,32 L59,56" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M56.9,50.9 L59,56 L53.4,54.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,45 A13,13 0 0 1 22.3,40.7" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="15" y="48" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\alpha_\text{r}$</div></foreignObject>
  <foreignObject x="47" y="5" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$n_2$</div></foreignObject>
  <foreignObject x="0" y="34" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$n_1$</div></foreignObject>
  </g>
  <foreignObject x="436" y="202" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{valo ei pääse ulos aineesta}$</div></foreignObject>
  <foreignObject x="436" y="227" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kokonaisheijastus}$</div></foreignObject>
  <rect x="436" y="252" width="170" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="253.5" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\sin\alpha_\text{r} = n_2/n_1$</div></foreignObject>
  <path d="M362,281.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,208)">
  <path d="M24,4 V15 M24,23 V28 M24,36 V41 M24,49 V60" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M1,40 L20,40" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M15.2,37.4 L20,40 L15.2,42.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M28,40 L62,40" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,37.4 L62,40 L57.2,42.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M28,40 L58,18" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M52.5,18.7 L58,18 L55.7,23.0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M46,40 A18,18 0 0 0 42.6,29.4" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="25" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\alpha$</div></foreignObject>
  <path d="M16,19 V32 M13,19 h6 M13,32 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="3.5" y="18" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$d$</div></foreignObject>
  </g>
  <foreignObject x="794" y="202" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{valo osuu hilaan}$</div></foreignObject>
  <foreignObject x="794" y="227" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{interferenssi}$</div></foreignObject>
  <rect x="794" y="252" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="253.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$d\sin\alpha = n\lambda$</div></foreignObject>
  <path d="M720,281.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>

Kokeen tehtävissä kannattaa ensin kysyä: mikä muuttuu? Jos vuo ei muutu, jännitettä ei synny. Kun valo siirtyy aineesta toiseen, taajuus säilyy eli pysyy samana. Nopeus ja aallonpituus kuitenkin muuttuvat. Valon värit sekä kirkkaat ja tummat kohdat selittyvät joko taittumisella tai interferenssillä. Interferenssi tarkoittaa, että aallot yhdistyvät ja vahvistavat tai heikentävät toisiaan. Tehtävässä on tunnistettava, kummasta ilmiöstä on kyse.

Nyt voimme vastata alun kysymykseen. Kaapelia pitkin siirretään mantereelta $40\,\text{kW}$:n teho. Kaapelin resistanssi on $0{,}50\,\Omega$. Jos jännite olisi $230\,\text{V}$, kaapelissa kulkisi virta $I = \tfrac{P}{U} \approx 174\,\text{A}$. Silloin kaapelin resistanssissa sisäenergiaksi muuttuisi noin $15\,\text{kW}$ eli $38\,\%$ tehosta. Häviöteho johdetaan kohdassa *Induktio ja vaihtovirta*. Jännitteellä $20\,\text{kV}$ virta on vain $2{,}0\,\text{A}$, ja häviö on $2{,}0\,\text{W}$. Häviö tarkoittaa tehoa, joka muuttuu kaapelin sisäenergiaksi eikä tule perille. Muuntajat nostavat jännitteen mantereella ja laskevat sen saaressa.

<svg data-fig="siirto" viewBox="0 0 600 360" role="img" aria-label="Kaavakuva mittakaavassa: sama 40 kilowatin teho siirretään kaapelilla. Kaapelin resistanssi on 0,50 ohmia. Ylempi palkki: jännitteellä 230 volttia virta on 174 ampeeria. Palkin ruskeanpunainen osa on teho, joka muuttuu kaapelin sisäenergiaksi. Se on 15 kilowattia eli 38 prosenttia koko palkista. Alempi palkki: jännitteellä 20 kilovolttia virta on 2,0 ampeeria. Sisäenergiaksi muuttuu vain 2,0 wattia eli 0,005 prosenttia. Palkissa tämä osa on ohuempi kuin viiva." style="max-width:100%;font-size:24px">
  <foreignObject x="194.5" y="7.5" width="211" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$P = 40\,\text{kW},\ R = 0{,}50\,\Omega$</div></foreignObject>
  <foreignObject x="24" y="59.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$U = 230\,\text{V}$</div></foreignObject>
  <foreignObject x="481" y="59.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#7048e8">$I \approx 174\,\text{A}$</div></foreignObject>
  <rect x="24" y="100" width="552" height="46" rx="4" fill="#eef5f9" stroke="#1f2933" stroke-width="2.5"/>
  <rect x="367.5" y="100" width="208.5" height="46" fill="#8f3b1b"/>
  <rect x="24" y="100" width="552" height="46" rx="4" fill="none" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="36" y="108.5" width="158" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{perille } 25\,\text{kW}$</div></foreignObject>
  <foreignObject x="494" y="108.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#ffffff">$15\,\text{kW}$</div></foreignObject>
  <foreignObject x="456" y="155.5" width="120" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#8f3b1b">$\text{häviö } 38\,\%$</div></foreignObject>
  <foreignObject x="24" y="199.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$U = 20\,\text{kV}$</div></foreignObject>
  <foreignObject x="481" y="199.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#7048e8">$I = 2{,}0\,\text{A}$</div></foreignObject>
  <rect x="24" y="240" width="552" height="46" rx="4" fill="#eef5f9" stroke="#1f2933" stroke-width="2.5"/>
  <rect x="574" y="240" width="2" height="46" fill="#8f3b1b"/>
  <rect x="24" y="240" width="552" height="46" rx="4" fill="none" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="36" y="248.5" width="220" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{perille lähes } 40\,\text{kW}$</div></foreignObject>
  <foreignObject x="343" y="295.5" width="233" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#8f3b1b">$\text{häviö } 2{,}0\,\text{W} = 0{,}005\,\%$</div></foreignObject>
</svg>

## Kaava: Magnetismi, induktio ja valo

### Magneettikenttä ja voimat

```kaavat
varattuun hiukkaseen kohdistuva magneettinen voima :: F_\text{M} = QvB_\perp
suoraan johtimeen kohdistuva magneettinen voima :: F_\text{M} = I\ell B_\perp
suoran virtajohtimen magneettivuon tiheys :: B = \frac{\mu_0}{2\pi r}\,I
pitkän käämin magneettivuon tiheys :: B = N\,\frac{\mu_0}{\ell}\,I
```

missä $F_\text{M}$ on magneettinen voima ($\text{N}$), $Q$ varaus ($\text{C}$), $v$ vauhti ($\text{m/s}$), $B$ magneettivuon tiheys ($\text{T}$), $\alpha$ nopeuden tai johtimen ja kentän välinen kulma, $B_\perp = B\sin\alpha$ se osa kentästä, joka on kohtisuorassa nopeutta tai johdinta vastaan, $r$ etäisyys johtimesta ($\text{m}$), $I$ virta ($\text{A}$), $\ell$ johtimen tai käämin pituus ($\text{m}$), $N$ kierrosten lukumäärä ja $\mu_0 = 4\pi \cdot 10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}$. Magneettinen voima ei muuta vauhtia. Johtimen kaava pätee pitkälle suoralle johtimelle. Käämin kaava pätee pitkän käämin keskellä.

Varattu hiukkanen liikkuu homogeenisessa magneettikentässä. Homogeeninen kenttä on joka kohdassa samanlainen. Hiukkasen massa on $m$ ($\text{kg}$), varaus $Q$ ja vauhti $v$. Nopeus on kohtisuorassa kenttää vastaan. Silloin magneettinen voima on koko ajan kohtisuorassa nopeutta vastaan, ja hiukkanen kulkee ympyrärataa. Radan säde on $r$ ($\text{m}$).

```pysahdy
Miksi magneettinen voima ei muuta varatun hiukkasen vauhtia?
---
Voima on koko ajan kohtisuorassa nopeutta vastaan. Siksi se muuttaa vain liikkeen suuntaa.
```

<svg data-fig="ympyra" viewBox="0 0 600 420" role="img" aria-label="Kaavakuva: positiivinen hiukkanen homogeenisessa magneettikentässä. Kenttä osoittaa paperiin sisään (vihreät ristit). Hiukkasen rata on ympyrä, joka on piirretty katkoviivalla. Hiukkanen kiertää ympyrää vastapäivään. Radalla on neljä kohtaa. Niissä sininen nopeusnuoli on radan suuntainen. Punainen nuoli on magneettinen voima. Se osoittaa ympyrän keskipisteeseen, kohtisuoraan nopeutta vastaan. Säde r on merkitty keskipisteestä rataan." style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-magnetismi-valo-ympyra.webp" x="0" y="0" width="600" height="425" preserveAspectRatio="none"/>
  <foreignObject x="302" y="169.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$r$</div></foreignObject>
  <foreignObject x="241" y="342" width="18" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$+$</div></foreignObject>
  <foreignObject x="381" y="202" width="18" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$+$</div></foreignObject>
  <foreignObject x="241" y="62" width="18" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$+$</div></foreignObject>
  <foreignObject x="101" y="202" width="18" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$+$</div></foreignObject>
  <foreignObject x="334" y="343.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <foreignObject x="264" y="299.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#c92a2a">$\overline{F}_\text{M}$</div></foreignObject>
  <foreignObject x="453" y="387.5" width="137" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#2b8a3e">$\overline{B}\ \text{paperiin}$</div></foreignObject>
</svg>

```johda
Varattu hiukkanen liikkuu vauhdilla $v$ kohtisuoraan homogeenista magneettikenttää $B$ vastaan. Hiukkasen massa on $m$ ja varaus $Q$. Johda hiukkasen ympyräradan säde $r$.
---
Magneettinen voima on kohtisuorassa nopeutta vastaan. Siksi voima ei muuta vauhtia. Se muuttaa vain liikkeen suuntaa. Hiukkanen on siis tasaisessa ympyräliikkeessä. Magneettinen voima on ainoa voima, joka vaikuttaa hiukkaseen. Newtonin 2. lain mukaan voima antaa hiukkaselle normaalikiihtyvyyden $a_\text{n} = \tfrac{v^2}{r}$:

$$F_\text{M} = ma_\text{n} = m\frac{v^2}{r}$$

Nopeus on kohtisuorassa kenttää vastaan. Siksi $B_\perp = B$. Varattuun hiukkaseen kohdistuva magneettinen voima on silloin $F_\text{M} = QvB$. Sijoitetaan voima yhtälöön:

$$QvB = m\frac{v^2}{r}$$

Jaetaan yhtälön molemmat puolet $v$:llä. Sitten ratkaistaan säde:

$$r = \frac{mv}{QB}$$

Tässä $Q$ on varauksen itseisarvo. Tulos pätee, kun vauhti on pieni verrattuna valon nopeuteen. Lisäksi painovoiman pitää olla hyvin pieni verrattuna magneettiseen voimaan.
```

### Induktio ja vaihtovirta

```kaavat
käämiin indusoituva jännite :: e = -N\frac{\Delta\Phi}{\Delta t}
generaattorissa käämiin indusoituvan sinimuotoisen vaihtojännitteen huippuarvo :: u_0 = NAB\cdot 2\pi f
sinimuotoisen vaihtojännitteen tehollinen arvo :: U_\text{eff} = \frac{u_0}{\sqrt{2}}
muuntaja :: \frac{N_1}{N_2} = \frac{U_1}{U_2} \approx \frac{I_2}{I_1}
```

missä $e$ on induktiojännite ($\text{V}$), $\Phi = BA$ magneettivuo ($\text{Wb}$), kun kenttä on kohtisuorassa pintaa $A$ vastaan, $u_0$ generaattorin jännitteen huippuarvo, $f$ pyörimistaajuus ($\text{Hz}$), $U_\text{eff}$ ja $u_0$ tehollinen arvo ja huippuarvo, indeksit $1$ ja $2$ muuntajan ensiö- ja toisiopuoli. Miinusmerkki on Lenzin laki: induktiovirta vastustaa vuon muutosta. Kun tanko liikkuu kentässä, sen jännite on $e = vB\ell$. Tämä pätee, kun nopeus $\overline{v}$, kenttä $\overline{B}$ ja tanko ovat kaikki kohtisuorassa toisiaan vastaan. Muuntajan yhtälö koskee vaihtojännitettä. Virtojen suhde on tasan yhtä suuri vain ideaalisessa muuntajassa. Ideaalisessa muuntajassa ei ole häviöitä.

Siirtojohtoa pitkin siirretään teho $P$ ($\text{W}$). Siirtojännite on $U$ ($\text{V}$), ja johdon resistanssi on $R$ ($\Omega$). Osa tehosta muuttuu johdon sisäenergiaksi. Sisäenergia siirtyy lämpönä ympäristöön. Tätä tehoa kutsutaan häviötehoksi $P_\text{h}$ ($\text{W}$). Häviöteho riippuu virrasta, joka kulkee johdossa.

```johda
Siirtojohtoa pitkin siirretään teho $P$ jännitteellä $U$. Johdon resistanssi on $R$. Johda johdon häviöteho $P_\text{h}$ ensin virran $I$ avulla ja sitten tehon $P$ ja jännitteen $U$ avulla.
---
Johdossa kulkeva virta saadaan siirrettävästä tehosta. Siirrettävä teho on $P = UI$. Siksi

$$I = \frac{P}{U}$$

Siirtojännite $U$ ei ole johdon yli. Johdon päiden välinen jännite on jännitehäviö johtimessa eli $RI$. Johdossa sisäenergiaksi muuttuva teho on tämän jännitteen ja virran tulo:

$$P_\text{h} = RI \cdot I = RI^2$$

Sijoitetaan virta tähän yhtälöön:

$$P_\text{h} = R\left(\frac{P}{U}\right)^2 = \frac{RP^2}{U^2}$$

Häviö on kääntäen verrannollinen siirtojännitteen neliöön. Oletetaan, että muuntaja nostaa siirtojännitteen $10$-kertaiseksi. Silloin virta pienenee kymmenesosaan, ja häviö pienenee sadasosaan.
```

### Valo

```kaavat
aaltoliikkeen perusyhtälö :: c = f\lambda
Wienin siirtymälaki :: \lambda_\text{max} = \frac{b}{T}
taittumislaki (Snellin laki) :: \frac{\sin\alpha_1}{\sin\alpha_2} = \frac{v_1}{v_2} = \frac{n_2}{n_1}
hilayhtälö :: d\sin\alpha = n\lambda
```

missä $c = 3{,}00 \cdot 10^8\,\text{m/s}$, $f$ taajuus, $\lambda$ aallonpituus, $T$ absoluuttinen lämpötila ($\text{K}$), $b = 2{,}898 \cdot 10^{-3}\,\text{m} \cdot \text{K}$, $n = \tfrac{c}{v}$ taitekerroin ja $v$ valon nopeus aineessa, $\alpha_1$ tulokulma ja $\alpha_2$ taitekulma normaalista, $d$ hilavakio, hilayhtälössä $\alpha$ maksimin suunta ja $n = 0, 1, 2, \ldots$ kertaluku (tässä $n$ ei ole taitekerroin; tehtävissä ja YO-vastauksissa kertaluku $k$). Normaali on suora, joka on kohtisuorassa rajapintaa vastaan. Ohuessa kalvossa matkaero on $2nd$, kun valo tulee lähes kohtisuoraan. Jos vain toinen heijastus kääntää aallon, $2nd = \left(k + \tfrac12\right)\lambda$ antaa vahvistavan interferenssin. Jos molemmat heijastukset kääntävät aallon, ehto on $2nd = k\lambda$.

Valo voi tulla aineesta, jossa taitekerroin on suurempi, aineeseen, jossa taitekerroin on pienempi ($n_1 > n_2$). Silloin taitekulma on suurempi kuin tulokulma. Rajakulma $\alpha_\text{r}$ on se tulokulma, jolla taitekulma on $90^\circ$. Kun tulokulma on suurempi kuin rajakulma, valo kokonaisheijastuu eli heijastuu kokonaan takaisin.

```pysahdy
Taittuuko valo kohti pinnan normaalia vai siitä poispäin, kun se tulee aineesta, jonka taitekerroin on suurempi, aineeseen, jonka taitekerroin on pienempi?
---
Silloin taitekulma on suurempi kuin tulokulma. Siksi säde taittuu pois normaalista.
```

<svg data-fig="rajakulma" viewBox="0 0 600 330" role="img" aria-label="Kaavakuva, ei lukuarvoja. Alhaalla on aine, jonka taitekerroin n 1 on suurempi. Ylhäällä on aine, jonka taitekerroin n 2 on pienempi. Pohjalla on lamppu. Se lähettää kaksi valonsädettä rajapintaan. Kohtiin, joissa säteet osuvat pintaan, on piirretty pinnan normaali katkoviivana. Vasemman säteen tulokulma on rajakulma alfa r. Sen taittunut säde kulkee pitkin rajapintaa. Taitekulma alfa 2 on siis 90 astetta. Heikko osa valosta heijastuu takaisin. Oikean säteen tulokulma on suurempi kuin rajakulma. Valo ei taitu ylempään aineeseen. Koko säde heijastuu takaisin. Tätä kutsutaan kokonaisheijastumiseksi." style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-magnetismi-valo-rajakulma.webp" x="1.2" y="1.2" width="597" height="335.8" preserveAspectRatio="none"/>
  <foreignObject x="226" y="195.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\alpha_\text{r}$</div></foreignObject>
  <foreignObject x="309.5" y="81.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\alpha_2 = 90^\circ$</div></foreignObject>
  <foreignObject x="331.5" y="205.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\alpha_1 > \alpha_\text{r}$</div></foreignObject>
  <foreignObject x="24" y="85.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$n_2$</div></foreignObject>
  <foreignObject x="24" y="171.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$n_1$</div></foreignObject>
  <foreignObject x="300" y="275.5" width="270" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#ffffff">$\text{kokonaisheijastuminen}$</div></foreignObject>
</svg>

```johda
Valo tulee aineesta, jonka taitekerroin on $n_1$. Se osuu rajapintaan, jonka toisella puolella on aine, jonka taitekerroin on $n_2 < n_1$. Johda kokonaisheijastumisen rajakulma $\alpha_\text{r}$.
---
Taittumislaki (Snellin laki) kertoo, miten tulokulma $\alpha_1$ ja taitekulma $\alpha_2$ liittyvät toisiinsa:

$$\frac{\sin\alpha_1}{\sin\alpha_2} = \frac{n_2}{n_1}$$

Rajakulmalla taittunut säde kulkee pitkin rajapintaa. Silloin $\alpha_1 = \alpha_\text{r}$ ja $\alpha_2 = 90^\circ$. Tiedetään, että $\sin 90^\circ = 1$. Siksi saadaan

$$\sin\alpha_\text{r} = \frac{n_2}{n_1}$$

Jos tulokulma on suurempi, taittumislaista tulisi $\sin\alpha_2 > 1$. Se on mahdotonta. Silloin valo ei taitu toiseen aineeseen. Se heijastuu kokonaan takaisin.
```

## Yleisiä virheitä {Virheet}

- **Voima kentän suuntaan.** Magneettinen voima on kohtisuorassa nopeutta ja kenttää vastaan. Negatiiviseen varaukseen voima osoittaa vastakkaiseen suuntaan.
- **Suuri kenttä, suuri jännite.** Induktiojännite riippuu siitä, kuinka nopeasti vuo muuttuu. Se ei riipu vuon suuruudesta.
- **Lenz vastustaa kenttää.** Induktiovirta vastustaa vuon muutosta. Esimerkiksi rengas vetää magneettia, joka loittonee eli menee kauemmas.
- **Häviö kaavasta $\tfrac{U^2}{R}$.** Siirtojännite ei ole johdon yli. Laske ensin virta $I = \tfrac{P}{U}$. Laske sitten häviöteho johdon resistanssista ja virrasta.
- **Huippuarvo ja tehollinen arvo sekaisin.** Pistorasian $230\,\text{V}$ on tehollinen arvo.
- **Kulma pinnasta.** Tulokulma ja taitekulma mitataan normaalista.
- **Pieni kulma hilassa.** Laske kulma ensin tangentista $\tan\theta = \tfrac{x}{L}$. Laske sini vasta sitten.
- **Wien celsiusasteina.** Wienin siirtymälaissa lämpötila on kelvineinä.

## Kertaa tarvittaessa {Kertaa}

- Kenttä ja voimat: [*Magneetit, magneettinen dipoli ja magneettikenttä*](fy7-1.html), [*Varatun hiukkasen liike sähkö- ja magneettikentässä*](fy7-2.html), [*Virtajohtimen ja käämin magneettikenttä*](fy7-3.html) ja [*Voima virtajohtimeen: sähkömoottori ja kaiutin*](fy7-4.html).
- Induktio: [*Sähkömagneettinen induktio*](fy7-5.html), [*Lenzin laki ja pyörrevirrat*](fy7-6.html), [*Generaattori ja vaihtovirta*](fy7-7.html) ja [*Muuntaja ja sähköenergian siirto*](fy7-8.html).
- Säteily ja valon kulku: [*Sähkömagneettinen säteily ja mustan kappaleen spektri*](fy7-9.html), [*Valon heijastuminen ja taittuminen*](fy7-10.html), [*Dispersio: prisma ja sateenkaari*](fy7-11.html) ja [*Kokonaisheijastuminen ja valokuitu*](fy7-12.html).
- Valo aaltona: [*Valon interferenssi ja diffraktio*](fy7-13.html), [*Ohuen kalvon interferenssi*](fy7-14.html) ja [*Valon polarisaatio*](fy7-15.html).
- Sovellukset: [*Soveltava luku: langaton lataus, induktioliesi ja kuituyhteys*](fy7-16.html).
